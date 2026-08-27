import config_data as config
from langchain_chroma import Chroma

class VectorStoreService(object):
    def __init__(self, embedding):
        # embedding：嵌入模型的传入
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name = config.collection_name,
            embedding_function = self.embedding,
            persist_directory = config.persist_directory,
        )

    def get_retriever(self):
        # 返回向量检索器，方便加入chain
        return self.vector_store.as_retriever(search_kwargs = {"k": config.similarity_threshold})
    
if __name__ == '__main__':
    from langchain_community.embeddings import DashScopeEmbeddings
    retriever = VectorStoreService(DashScopeEmbeddings(
        model = config.embedding_model_name,
        dashscope_api_key = config.dashscope_api_key,
        )).get_retriever()

    res = retriever.invoke("体重180斤，尺码推荐")
    print(res)