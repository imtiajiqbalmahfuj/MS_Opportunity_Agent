import os
import smtplib
from email.message import EmailMessage
import pandas as pd
from duckduckgo_search import DDGS
import datetime
import time

def get_searches():
    # Tailored to user's CV and preferences
    topics = '"GIS" OR "Remote Sensing" OR "Geoinformatics" OR "Geography" OR "Environmental Science" OR "Geospatial Data Science" OR "GeoAI" OR "Machine Learning" OR "GEE" OR "Climate Change"'
    countries = '"USA" OR "UK" OR "Canada" OR "Australia" OR "Europe"'
    opps = '"MS" OR "Master" OR "MSc" OR "fully funded" OR "scholarship" OR "RA" OR "TA" OR "seeking students" OR "Professor"'
    
    priority_unis = [
        "University of Melbourne", "University of Western Australia", "UNSW Sydney", "University of Queensland", "Griffith University", "RMIT", "Murdoch University",
        "McMaster", "Queen's University", "McGill", "University of Ottawa", "University of Toronto", "UBC", "University of Waterloo", "University of Calgary", "University of Guelph", "Dalhousie", "Western University", "Université de Montréal", "Concordia University", "York University", "University of Victoria", "UNB", "University of Lethbridge", "University of Saskatchewan", "Memorial University", "University of Manitoba",
        "University of Edinburgh", "LSE", "University of Manchester", "University of Leeds", "Swansea", "University of Brighton", "University of Hull",
        "Yale", "UT Austin", "Texas A&M", "University of Houston", "Texas Tech", "UT Dallas", "Penn State", "University at Albany", "Northern Arizona University", "University of Kansas", "UTSA", "University of Northern Iowa"
    ]
    
    import random
    # Select random subsets of priority universities to append to search queries each day
    # This prevents the query string from becoming too long for DuckDuckGo
    sample_unis_1 = " OR ".join(f'"{u}"' for u in random.sample(priority_unis, 5))
    sample_unis_2 = " OR ".join(f'"{u}"' for u in random.sample(priority_unis, 5))

    queries = [
        # Search LinkedIn via general DDG
        f'{opps} {topics} {countries} site:linkedin.com/posts',
        f'{opps} {topics} {countries} site:linkedin.com/in',
        # Search Twitter
        f'{opps} {topics} {countries} site:twitter.com',
        f'{opps} {topics} {countries} site:x.com',
        # General academic/university pages
        f'{opps} {topics} {countries} "apply" "deadline"',
        # Specific phrases
        f'"Professor seeking MS students" {topics} {countries}',
        f'"fully funded MS position" {topics} {countries}',
        # Priority University Queries
        f'({sample_unis_1}) {opps} {topics}',
        f'({sample_unis_2}) {opps} {topics}'
    ]
    
    all_results = []
    
    with DDGS() as ddgs:
        for idx, query in enumerate(queries):
            print(f"Running query {idx + 1}/{len(queries)}: {query[:50]}...")
            try:
                # timelimit='d' gets results from the past day
                results = ddgs.text(query, timelimit='d', max_results=30)
                if results:
                    for r in results:
                        all_results.append({
                            'Title': r.get('title', ''),
                            'URL': r.get('href', ''),
                            'Snippet': r.get('body', ''),
                            'Query_Source': query
                        })
            except Exception as e:
                print(f"Error searching {query}: {e}")
            
            # small delay to avoid rate limiting
            time.sleep(3)
                
    return pd.DataFrame(all_results)

def send_email(df):
    email_address = os.environ.get('SENDER_EMAIL')
    email_password = os.environ.get('SENDER_PASSWORD')
    to_email = "imtiajiqbal.ruet@gmail.com"  # The user's email
    
    if not email_address or not email_password:
        print("SENDER_EMAIL or SENDER_PASSWORD not found in environment variables. Saving locally only.")
        if not df.empty:
            df.to_excel("opportunities.xlsx", index=False)
            print("Saved results to opportunities.xlsx.")
        return

    msg = EmailMessage()
    msg['Subject'] = f"Daily MS & Research Opportunities - {datetime.date.today()}"
    msg['From'] = email_address
    msg['To'] = to_email
    
    if df.empty:
        msg.set_content("No new MS opportunities found in the past day based on your criteria.\n\nBest,\nYour Personal AI Agent")
    else:
        msg.set_content(f"Hello Imtiaj,\n\nI found {len(df)} new opportunities matching your interests today! Please see the attached Excel file for details.\n\nBest,\nYour Personal AI Agent")
        
        # Save to excel
        excel_filename = f"opportunities_{datetime.date.today()}.xlsx"
        df.to_excel(excel_filename, index=False)
        
        try:
            with open(excel_filename, 'rb') as f:
                excel_data = f.read()
            msg.add_attachment(excel_data, maintype='application', subtype='vnd.openxmlformats-officedocument.spreadsheetml.sheet', filename=excel_filename)
        except Exception as e:
            print(f"Failed to attach file: {e}")
            msg.set_content(f"Hello Imtiaj,\n\nI found {len(df)} new opportunities matching your interests today, but failed to attach the Excel file.\n\nBest,\nYour Personal AI Agent")
        
    try:
        # Using Gmail SMTP by default
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(email_address, email_password)
            smtp.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

if __name__ == "__main__":
    print("Starting daily MS opportunity search...")
    df = get_searches()
    
    # Drop duplicates if any URLs match
    if not df.empty:
        df = df.drop_duplicates(subset=['URL'])
    
    print(f"Found {len(df)} unique opportunities.")
    send_email(df)
    print("Agent run complete.")
