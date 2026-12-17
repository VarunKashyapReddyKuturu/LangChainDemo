from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

def langsmith_integration_demo():
    load_dotenv()
    informational_content = """
    Dario Gabriele Amodei (born January 13, 1983) is an American artificial intelligence (AI) entrepreneur and researcher, 
    who is the co-founder and CEO of Anthropic, the company behind the large language model series Claude. 
    At over US$1.5 trillion as of November 2026, Anthropic is one of the most valuable AI pure play companies, 
    rivaled by OpenAI. As of November 2026, the Bloomberg Billionaires Index estimates his net worth to be US$21.6 billion.
    Amodei earned a doctorate in biophysics from Princeton University. 
    From 2014 to 2016, he worked on machine learning at Baidu and Google Brain. 
    He joined OpenAI, where he led an AI safety team and a team studying scaling laws, 
    and became the vice president of research. At OpenAI, he worked on the development of GPT-2, 
    GPT-3, and reinforcement learning from human feedback. He and his sister Daniela Amodei left OpenAI following a dispute with the company leadership. 
    In 2021, Dario co-founded Anthropic along with Daniela and five other former senior members of OpenAI. Amodei has led an AI safety culture at Anthropic, 
    and has expressed a probability of catastrophic harm from AI at 10–25%.[1] He has advocated for democratic nations to maintain an AI lead to deter authoritarian nations, especially China, via advanced military AI and semiconductor export controls.[2][3][4] Since 2026, Amodei has called for coordinating to slow down AI development, especially recursive self-improvement, while engaging China in arms control-analogous diplomacy.
    [4]Time listed Amodei as one of the world's 100 most influential people in 2025 and 2026, and named him its 2026 Person of the Year.
    [5]Early life Dario Amodei was born on January 13, 1983 in San Francisco. His sister, Daniela, was born four years later.[6] His father, Riccardo Amodei, an Italian leather craftsman from Massa Marittima, Tuscany, died of hepatitis C when Dario was 23 years old.[6][7][8] His mother, Elena Engel, a Jewish American born in Chicago, worked as a project manager for library renovations.[9][10]
    Dario grew up in San Francisco and graduated from Lowell High School.[9] As a student Dario told classmates and teachers he was worried Y2K could crash the world's computer systems and cause havoc.[9][11] He was a member of the USA Physics Olympiad team in 2000.[12] He also ran on the Lowell cross country and track teams, coming in 3rd at San Francisco All-City in the 800 meters in 2001.[13][14] Amodei began college at Caltech, where he worked with Tom Tombrello as one of his Physics 11 students. In 2004, he transferred to Stanford University, where, in 2006, he received a bachelor's degree in physics.[15][9] He became a Hertz fellow and received a doctorate in biophysics and computational neuroscience from Princeton University. In 2011, he started studying cancer cells as a postdoctoral researcher at the Stanford University School of Medicine.[16][9]
    Amodei became interested in the writings of Ray Kurzweil and Eliezer Yudkowsky, especially their works on the singularity and transhumanism.[9] A high-school friend said he regularly talked about topics such as neural interfaces, mind uploads, and the prospect of indefinite human lifespans.[13] In 2008, he became active on the email lists and forums of GiveWell, a global health charity evaluator.[9]
    """
    summary_prompt_template = """
     given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """
    prompt_template = PromptTemplate(input_variables=["information"],
                                     template= summary_prompt_template)

    llm = ChatOllama(model="qwen3.8:27b")
    chain = prompt_template | llm

    response = chain.invoke(input = {"information": informational_content})
    print(response.content)

def main():
    print("langsmith_integration_demo")
    langsmith_integration_demo()

if __name__ == "__main__":
    main()