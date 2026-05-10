import serpapi
from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')
serpapi_key = os.getenv('SERP_API_KEY')

serp_client = serpapi.Client(api_key=serpapi_key)
chat_client = OpenAI(api_key=openai_api_key)

current_year = datetime.now().year

def Validate_Artist( artist_name, llm=chat_client ):
    prompt = f"""
            Please tell me if the name that i will list below is an actual artist. If the name is anything, but not an actual
            artist, say "Not an artist". Is this IS and artist, say "OK." Don't say anything else under any circumstances.
            Artist name: {artist_name}
            """
    response = llm.chat.completions.create(
        model='gpt-4.1',
        messages=[{'role': 'user', 'content': prompt }],
        max_completion_tokens=10
    )
    completion = response.choices[0].message.content
    return str(completion)

def Get_Serp_Response( artist, year=current_year, serp=serp_client ):

    is_artist_ok = Validate_Artist( artist )

    if is_artist_ok != 'OK.':
        return 'This is not an artist.'

    try:
        result= serp.search(
            q = f"{artist} {year} concert tour dates and locations",
            engine='google',
            gl='pl',
            hl='en',
        )
        serp_response = ""
        for item in result['organic_results']:
            serp_response += item['snippet'] + '\n' + '-------' + '\n'
        return serp_response
    except Exception as e:
        return f"Exception detected: {e}"


def Summarise_Search(search, artist, llm=chat_client):
    if search == 'The serp api has timed out. try again.':
        return search

    elif search == 'This is not an artist.':
        return search

    prompt = f"""Please summarise the search results that i will give you at the end of this prompt. The search message was:
            "{artist} concert tour dates and locations". If the artist does not tour anymore, respond with: "I'm sorry, but this artist does not tour anymore."
            The format i want them to be in is like this:
            date, location
            i want it to be from the earliest date to the latest. Start the response with a line, like: here are the dates and locations
            of {artist} concerts. Then give me only these dates and locations, don't say anything else.
            search results are as below:
            {search}
            """
    response = llm.chat.completions.create(
        model='gpt-4.1',
        messages=[{'role': 'user', 'content': prompt}],
        max_completion_tokens=5000
    )
    completion = response.choices[0].message.content
    return str(completion)

def Search_Wrapper( artist, year=current_year ):
    serp_response = Get_Serp_Response( artist, year )
    return Summarise_Search( serp_response, artist )