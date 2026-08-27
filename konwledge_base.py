""""知识库"""
import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime


def check_md5(md5_str: str):
    """"检查传入的md5字符串是否已被处理过"""
    if not os.path.exists(config.md5_path):
        # if进入表示文件不存在
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()     # 处理字符串前后的空格
            if line == md5_str:
                return True         # 已处理过
            return False

def save_md5(md5_str: str):
    """记录传入的md5字符串到文件保存"""
    with open(config.md5_path, 'a', encoding="utf-8") as f:
        f.write(md5_str + '\n')

def get_string_md5(input_str: str, encoding='utf-8'):
    """转换传入的字符串为md5字符串"""

    # 将字符串转化为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    # 创建md5对象
    md5_obj = hashlib.md5()         # 得到md对象
    md5_obj.update(str_bytes)       # 更新内容（传入即将要转换的字节数组）
    md5_hex = md5_obj.hexdigest()   # 得到md5的十六进制字符串

    return md5_hex

class KonwledgeBaseService(object):
    def __init__(self):
        # 如果文件夹不存在则创建，存在则跳过
        os.makedirs(config.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name = config.collection_name,       # 数据库表名
            embedding_function = DashScopeEmbeddings(
                model = config.embedding_model_name,
                dashscope_api_key = config.dashscope_api_key,
                ),
            persist_directory = config.persist_directory,   # 数据库本地存储文件夹
        )   # 向量存储的实力 Chroma向量库对象

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size = config.chunk_size,         # 分割后的文本段最大长度
            chunk_overlap = config.chunk_overlap,   # 连续文本段之间的字符重叠数量
            separators = config.separators,         # 自然段落划分的符号
            length_function = len,                  # python自带的len函数做长度统计的依据
        )   #文本分割器的对象

    def upload_by_str(self, data, filename):
        """"将传入的字符串进行向量化，存入向量数据库"""
        # 先得到传入字符串的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已存在知识库中"
        
        if len(data) > config.max_split_char_number:
            konwledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            konwledge_chunks = [data]
        
        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "小曹",
        }

        self.chroma.add_texts(      # 内容就加载到向量库中了
            konwledge_chunks,
            metadatas = [metadata for _ in konwledge_chunks],
        )

        # 表示已经处理过数据
        save_md5(md5_hex)
        return "[成功]内容已经成功载入向量库"

if __name__ == '__main__':
    service = KonwledgeBaseService()
    r = service.upload_by_str("周杰伦", "testfile")
    print(r)