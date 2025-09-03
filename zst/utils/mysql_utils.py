import yaml
import os
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 创建基类
Base = declarative_base()

class EssayModel(Base):
    """
    Essay实体的数据库模型类
    对应数据库中的essays表
    """
    __tablename__ = 'essays'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    author = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String(100))
    tags = Column(String(255))  # 以逗号分隔的标签字符串
    created_time = Column(DateTime, default=datetime.now)
    updated_time = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    def __repr__(self):
        return f"<EssayModel(title='{self.title}', author='{self.author}')>"
    
    def to_dict(self):
        """
        将模型对象转换为字典
        """
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'content': self.content,
            'category': self.category,
            'tags': self.tags.split(',') if self.tags else [],
            'created_time': self.created_time.isoformat() if self.created_time else None,
            'updated_time': self.updated_time.isoformat() if self.updated_time else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        从字典创建模型对象
        """
        tags = ','.join(data.get('tags', [])) if data.get('tags') else ''
        return cls(
            title=data.get('title', ''),
            author=data.get('author', ''),
            content=data.get('content', ''),
            category=data.get('category', ''),
            tags=tags,
            created_time=data.get('created_time'),
            updated_time=data.get('updated_time')
        )


class MySQLUtils:
    """
    MySQL数据库操作工具类（基于SQLAlchemy ORM）
    提供数据库连接、表操作、数据增删改查等功能
    """
    
    def __init__(self, config_file=None, host=None, port=None, username=None, password=None, database=None):
        """
        初始化数据库连接
        
        Args:
            config_file (str): 配置文件路径
            host (str): 数据库主机地址
            port (int): 数据库端口
            username (str): 用户名
            password (str): 密码
            database (str): 数据库名
        """
        # 如果提供了配置文件，则从配置文件读取配置
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
                db_config = config.get('database', {}).get('mysql', {})
                host = db_config.get('host', host)
                port = db_config.get('port', port)
                username = db_config.get('username', username)
                password = db_config.get('password', password)
                database = db_config.get('database', database)
                charset = db_config.get('charset', 'utf8mb4')
        else:
            # 使用传入的参数或默认值
            host = host or 'localhost'
            port = port or 3306
            username = username or 'root'
            password = password or 'password'
            database = database or 'test_db'
            charset = 'utf8mb4'
        
        # 创建数据库引擎
        self.engine = create_engine(
            f'mysql+pymysql://{username}:{password}@{host}:{port}/{database}?charset={charset}',
            echo=False,  # 设置为True可以查看SQL语句
            pool_pre_ping=True,  # 启用连接池预检查
            pool_recycle=3600    # 连接回收时间（秒）
        )
        
        # 创建会话工厂
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
        # 创建数据表
        self.create_tables()
    
    def create_tables(self):
        """
        创建所有数据表
        """
        try:
            Base.metadata.create_all(bind=self.engine)
            logger.info("数据表创建成功")
        except Exception as e:
            logger.error(f"创建数据表失败: {e}")
            raise
    
    def get_session(self):
        """
        获取数据库会话
        
        Returns:
            Session: 数据库会话对象
        """
        return self.SessionLocal()
    
    def add_essay(self, essay_data):
        """
        添加文章记录
        
        Args:
            essay_data (dict): 文章数据字典
            
        Returns:
            EssayModel: 添加的文章对象
        """
        session = self.get_session()
        try:
            essay = EssayModel.from_dict(essay_data)
            session.add(essay)
            session.commit()
            session.refresh(essay)
            logger.info(f"文章添加成功: {essay.title}")
            return essay
        except Exception as e:
            session.rollback()
            logger.error(f"添加文章失败: {e}")
            raise
        finally:
            session.close()
    
    def get_essay_by_id(self, essay_id):
        """
        根据ID查询文章
        
        Args:
            essay_id (int): 文章ID
            
        Returns:
            EssayModel: 文章对象，不存在则返回None
        """
        session = self.get_session()
        try:
            essay = session.query(EssayModel).filter(EssayModel.id == essay_id).first()
            return essay
        except Exception as e:
            logger.error(f"查询文章失败: {e}")
            raise
        finally:
            session.close()
    
    def get_essays_by_author(self, author):
        """
        根据作者查询文章列表
        
        Args:
            author (str): 作者名
            
        Returns:
            list: 文章对象列表
        """
        session = self.get_session()
        try:
            essays = session.query(EssayModel).filter(EssayModel.author == author).all()
            return essays
        except Exception as e:
            logger.error(f"查询文章列表失败: {e}")
            raise
        finally:
            session.close()
    
    def update_essay(self, essay_id, update_data):
        """
        更新文章信息
        
        Args:
            essay_id (int): 文章ID
            update_data (dict): 更新数据
            
        Returns:
            bool: 更新是否成功
        """
        session = self.get_session()
        try:
            essay = session.query(EssayModel).filter(EssayModel.id == essay_id).first()
            if not essay:
                return False
            
            # 更新字段
            for key, value in update_data.items():
                if hasattr(essay, key):
                    if key == 'tags' and isinstance(value, list):
                        setattr(essay, key, ','.join(value))
                    else:
                        setattr(essay, key, value)
            
            essay.updated_time = datetime.now()
            session.commit()
            logger.info(f"文章更新成功: {essay_id}")
            return True
        except Exception as e:
            session.rollback()
            logger.error(f"更新文章失败: {e}")
            raise
        finally:
            session.close()
    
    def delete_essay(self, essay_id):
        """
        删除文章
        
        Args:
            essay_id (int): 文章ID
            
        Returns:
            bool: 删除是否成功
        """
        session = self.get_session()
        try:
            essay = session.query(EssayModel).filter(EssayModel.id == essay_id).first()
            if not essay:
                return False
            
            session.delete(essay)
            session.commit()
            logger.info(f"文章删除成功: {essay_id}")
            return True
        except Exception as e:
            session.rollback()
            logger.error(f"删除文章失败: {e}")
            raise
        finally:
            session.close()
    
    def list_all_essays(self, limit=100, offset=0):
        """
        获取所有文章列表（分页）
        
        Args:
            limit (int): 每页数量
            offset (int): 偏移量
            
        Returns:
            list: 文章对象列表
        """
        session = self.get_session()
        try:
            essays = session.query(EssayModel).offset(offset).limit(limit).all()
            return essays
        except Exception as e:
            logger.error(f"获取文章列表失败: {e}")
            raise
        finally:
            session.close()

# 使用示例
if __name__ == "__main__":
    # 从配置文件创建数据库工具实例
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'conf', 'zst_config.yml')
    db_utils = MySQLUtils(config_file=config_path)
    
    # 使用示例：
    # 1. 添加文章
    # essay_data = {
    #     'title': '测试文章',
    #     'author': '张三',
    #     'content': '这是文章内容',
    #     'category': '技术',
    #     'tags': ['Python', 'ORM', 'MySQL']
    # }
    # db_utils.add_essay(essay_data)
    
    # 2. 查询文章
    # essay = db_utils.get_essay_by_id(1)
    # if essay:
    #     print(essay.to_dict())
    
    # 3. 更新文章
    # db_utils.update_essay(1, {'title': '更新后的标题'})
    
    # 4. 删除文章
    # db_utils.delete_essay(1)
    
    print("MySQL工具类已定义，使用前请先安装依赖: pip install sqlalchemy pymysql pyyaml")