# Write code below 💖
  
from openai import OpenAI
from dotenv import dotenv_values

config = dotenv_values(".env")
base_url = config['BASE_URL']
api_key = config['API_KEY']
def generate_blog(paragraph_topic):
    client = OpenAI(api_key=api_key, base_url=base_url)
    response = client.chat.completions.create(
        model = 'DeepSeek-V3',
        messages=[
        {"role": "system", "content": "Write a paragraph about the following topic."},
        {"role": "user", "content": paragraph_topic}
        ],
        max_tokens = 400, # 300 words
        temperature = 0.3
    )
    retrieve_blog = response.choices[0].message.content
    return retrieve_blog

keep_writting = True
while keep_writting:
    answer = input('do you want extra contents Y for yes and other input for no')
    if answer == 'Y':
        paragraph_topic = input('enter the topic of paragraph')
        paragraph = generate_blog(paragraph_topic)
        print(paragraph)
    else:
        keep_writting = False
