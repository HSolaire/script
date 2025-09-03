import os
import json
import csv
from typing import List, Dict, Any, Optional


class FileUtils:
    """
    文件操作工具类
    提供常用的文件读写操作方法
    """

    @staticmethod
    def read_text_file(file_path: str, encoding: str = 'utf-8') -> str:
        """
        读取文本文件内容

        Args:
            file_path (str): 文件路径
            encoding (str): 文件编码，默认为utf-8

        Returns:
            str: 文件内容

        Raises:
            FileNotFoundError: 文件不存在
            IOError: 读取文件时发生错误
        """
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                return file.read()
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {file_path}")
        except Exception as e:
            raise IOError(f"读取文件时发生错误: {e}")

    @staticmethod
    def write_text_file(file_path: str, content: str, encoding: str = 'utf-8', mode: str = 'w') -> bool:
        """
        写入文本文件

        Args:
            file_path (str): 文件路径
            content (str): 要写入的内容
            encoding (str): 文件编码，默认为utf-8
            mode (str): 写入模式，'w'为覆盖写入，'a'为追加写入

        Returns:
            bool: 写入是否成功

        Raises:
            IOError: 写入文件时发生错误
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            with open(file_path, mode, encoding=encoding) as file:
                file.write(content)
            return True
        except Exception as e:
            raise IOError(f"写入文件时发生错误: {e}")

    @staticmethod
    def read_lines(file_path: str, encoding: str = 'utf-8') -> List[str]:
        """
        逐行读取文件内容

        Args:
            file_path (str): 文件路径
            encoding (str): 文件编码，默认为utf-8

        Returns:
            List[str]: 文件每一行组成的列表

        Raises:
            FileNotFoundError: 文件不存在
            IOError: 读取文件时发生错误
        """
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                return [line.rstrip('\n') for line in file.readlines()]
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {file_path}")
        except Exception as e:
            raise IOError(f"读取文件时发生错误: {e}")

    @staticmethod
    def write_lines(file_path: str, lines: List[str], encoding: str = 'utf-8', mode: str = 'w') -> bool:
        """
        逐行写入文件

        Args:
            file_path (str): 文件路径
            lines (List[str]): 要写入的行列表
            encoding (str): 文件编码，默认为utf-8
            mode (str): 写入模式，'w'为覆盖写入，'a'为追加写入

        Returns:
            bool: 写入是否成功

        Raises:
            IOError: 写入文件时发生错误
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            with open(file_path, mode, encoding=encoding) as file:
                for line in lines:
                    file.write(line + '\n')
            return True
        except Exception as e:
            raise IOError(f"写入文件时发生错误: {e}")

    @staticmethod
    def read_json(file_path: str, encoding: str = 'utf-8') -> Dict[str, Any]:
        """
        读取JSON文件

        Args:
            file_path (str): JSON文件路径
            encoding (str): 文件编码，默认为utf-8

        Returns:
            Dict[str, Any]: 解析后的JSON数据

        Raises:
            FileNotFoundError: 文件不存在
            json.JSONDecodeError: JSON格式错误
            IOError: 读取文件时发生错误
        """
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                return json.load(file)
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {file_path}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"JSON格式错误: {e}")
        except Exception as e:
            raise IOError(f"读取文件时发生错误: {e}")

    @staticmethod
    def write_json(file_path: str, data: Dict[str, Any], encoding: str = 'utf-8', indent: int = 2) -> bool:
        """
        写入JSON文件

        Args:
            file_path (str): JSON文件路径
            data (Dict[str, Any]): 要写入的JSON数据
            encoding (str): 文件编码，默认为utf-8
            indent (int): JSON缩进空格数

        Returns:
            bool: 写入是否成功

        Raises:
            IOError: 写入文件时发生错误
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            with open(file_path, 'w', encoding=encoding) as file:
                json.dump(data, file, ensure_ascii=False, indent=indent)
            return True
        except Exception as e:
            raise IOError(f"写入文件时发生错误: {e}")

    @staticmethod
    def read_csv(file_path: str, encoding: str = 'utf-8') -> List[Dict[str, str]]:
        """
        读取CSV文件

        Args:
            file_path (str): CSV文件路径
            encoding (str): 文件编码，默认为utf-8

        Returns:
            List[Dict[str, str]]: CSV数据，以字典列表形式返回

        Raises:
            FileNotFoundError: 文件不存在
            IOError: 读取文件时发生错误
        """
        try:
            with open(file_path, 'r', encoding=encoding) as file:
                reader = csv.DictReader(file)
                return list(reader)
        except FileNotFoundError:
            raise FileNotFoundError(f"文件不存在: {file_path}")
        except Exception as e:
            raise IOError(f"读取文件时发生错误: {e}")

    @staticmethod
    def write_csv(file_path: str, data: List[Dict[str, Any]], fieldnames: Optional[List[str]] = None,
                  encoding: str = 'utf-8') -> bool:
        """
        写入CSV文件

        Args:
            file_path (str): CSV文件路径
            data (List[Dict[str, Any]]): 要写入的CSV数据
            fieldnames (Optional[List[str]]): 字段名列表，如果为None则从数据中推断
            encoding (str): 文件编码，默认为utf-8

        Returns:
            bool: 写入是否成功

        Raises:
            IOError: 写入文件时发生错误
        """
        try:
            # 确保目录存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            # 如果没有提供字段名，则从数据中推断
            if fieldnames is None and data:
                fieldnames = list(data[0].keys())

            with open(file_path, 'w', encoding=encoding, newline='') as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            return True
        except Exception as e:
            raise IOError(f"写入文件时发生错误: {e}")

    @staticmethod
    def file_exists(file_path: str) -> bool:
        """
        检查文件是否存在

        Args:
            file_path (str): 文件路径

        Returns:
            bool: 文件是否存在
        """
        return os.path.exists(file_path)

    @staticmethod
    def delete_file(file_path: str) -> bool:
        """
        删除文件

        Args:
            file_path (str): 文件路径

        Returns:
            bool: 删除是否成功

        Raises:
            FileNotFoundError: 文件不存在
            IOError: 删除文件时发生错误
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            else:
                raise FileNotFoundError(f"文件不存在: {file_path}")
        except Exception as e:
            raise IOError(f"删除文件时发生错误: {e}")

    @staticmethod
    def get_file_size(file_path: str) -> int:
        """
        获取文件大小（字节）

        Args:
            file_path (str): 文件路径

        Returns:
            int: 文件大小（字节）

        Raises:
            FileNotFoundError: 文件不存在
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        return os.path.getsize(file_path)

    @staticmethod
    def append_to_file(file_path: str, content: str, encoding: str = 'utf-8') -> bool:
        """
        追加内容到文件

        Args:
            file_path (str): 文件路径
            content (str): 要追加的内容
            encoding (str): 文件编码，默认为utf-8

        Returns:
            bool: 追加是否成功
        """
        return FileUtils.write_text_file(file_path, content, encoding, mode='a')
