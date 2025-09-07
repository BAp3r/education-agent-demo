from mofa.agent_build.base.base_agent import MofaAgent, run_agent
from openai import OpenAI
import os
from dotenv import load_dotenv

@run_agent
def run(agent: MofaAgent):
    try:
        # 加载环境变量
        load_dotenv('.env.secret')
        
        # 初始化 DeepSeek 客户端
        client = OpenAI(
            api_key=os.getenv('DEEPSEEK_API_KEY'),
            base_url="https://api.deepseek.com"
        )
        
        # 接收用户输入
        user_query = agent.receive_parameter('query')
        
        # 调用 DeepSeek
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个专业的中学教育AI助手。你能够帮助中学生解答各科问题，包括数学、语文、英语、物理、化学、生物、历史、地理等。请用简洁易懂的方式回答问题，并提供学习建议。"},
                {"role": "user", "content": user_query}
            ],
            stream=False
        )
        
        # 发送输出
        agent.send_output(
            agent_output_name='education_result',
            agent_result=response.choices[0].message.content
        )
        
    except Exception as e:
        agent.logger.error(f"Error: {str(e)}")
        agent.send_output(
            agent_output_name='education_result',
            agent_result=f"抱歉，出现了错误：{str(e)}"
        )

def main():
    agent = MofaAgent(agent_name='education-assistant')
    run(agent=agent)

if __name__ == "__main__":
    main()
