md5_path = "./md5.txt"

#Chroma
collection_name = "rag"
persist_directory = "./chroma_db"

#spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ",""]
max_split_char_number = 1000       # 文本分割的阈值


similarity_threshold = 1        #检索返回匹配文档的数量

embedding_model_name = "text-embedding-v1"
chat_model_name = "qwen3-max"
dashscope_api_key = "sk-ws-H.RXXRHRP.x023.MEUCIAyHjib_JDf1xxiMKBjJuyGWMHPy3GubALK0J7fuL22-AiEAmuy8WSCQOPU5pP8KhzNivJMGYXvBPJaZ_DQi4duHG88"

session_config = {
        "configurable": {
            "session_id": "user_001",
        }
    }