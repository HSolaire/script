

class Essay:
    """
    Essay类用于表示一篇文章或论文实体
    包含文章的基本信息和相关操作
    """

    def __init__(self, title="", author="", content="", category="", tags=None, created_time=None, updated_time=None):
        """
        初始化Essay对象

        Args:
            title (str): 文章标题
            author (str): 作者
            content (str): 文章内容
            category (str): 文章分类
            tags (list): 文章标签列表
            created_time (datetime): 创建时间
            updated_time (datetime): 更新时间
        """
        self.title = title
        self.author = author
        self.content = content
        self.category = category
        self.tags = tags if tags is not None else []
        self.created_time = created_time
        self.updated_time = updated_time

    def add_tag(self, tag):
        """
        添加标签

        Args:
            tag (str): 标签
        """
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag):
        """
        移除标签

        Args:
            tag (str): 要移除的标签
        """
        if tag in self.tags:
            self.tags.remove(tag)

    def update_content(self, new_content):
        """
        更新文章内容

        Args:
            new_content (str): 新的文章内容
        """
        self.content = new_content

    def get_summary(self, length=100):
        """
        获取文章摘要

        Args:
            length (int): 摘要长度

        Returns:
            str: 文章摘要
        """
        if len(self.content) <= length:
            return self.content
        return self.content[:length] + "..."

    def to_dict(self):
        """
        将Essay对象转换为字典格式

        Returns:
            dict: 包含文章信息的字典
        """
        return {
            "title": self.title,
            "author": self.author,
            "content": self.content,
            "category": self.category,
            "tags": self.tags,
            "created_time": self.created_time.isoformat() if self.created_time else None,
            "updated_time": self.updated_time.isoformat() if self.updated_time else None
        }

    def __str__(self):
        """
        返回文章的字符串表示

        Returns:
            str: 文章标题和作者信息
        """
        return f"Essay(title='{self.title}', author='{self.author}')"

    def __repr__(self):
        """
        返回文章的详细字符串表示

        Returns:
            str: 文章的详细信息
        """
        return self.__str__()
