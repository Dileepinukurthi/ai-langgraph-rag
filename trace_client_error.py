import inspect
import langchain_openai
import langchain_community
import openai

print("langchain_openai:", inspect.getfile(langchain_openai))
print("langchain_community:", inspect.getfile(langchain_community))
print("openai:", inspect.getfile(openai))
