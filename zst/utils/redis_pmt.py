import redis
import time


def persist_all_keys(host='localhost', port=6379, db=0, batch_size=1000):
    """
    将指定 Redis 数据库中的所有 key 设置为永不过期（移除过期时间）

    Args:
        host (str): Redis 服务器地址
        port (int): Redis 服务器端口
        db (int): Redis 数据库编号
        batch_size (int): 每次 SCAN 迭代返回的 key 数量
    """
    try:
        # 连接 Redis
        r = redis.Redis(host=host, port=port, db=db, decode_responses=True)

        print(f"连接到 Redis {host}:{port} DB{db}...")
        print("开始处理所有 key 设置为永不过期...")

        cursor = '0'
        total_processed = 0

        # 使用 Pipeline 批量操作提升效率
        pipe = r.pipeline()

        while cursor != 0:
            # 使用 SCAN 命令非阻塞地迭代 key
            cursor, keys = r.scan(cursor=cursor, count=batch_size)

            if keys:
                for key in keys:
                    # 对每个 key 执行 PERSIST 操作
                    pipe.persist(key)
                # 执行批量 PERSIST
                pipe_results = pipe.execute()
                persisted_count = sum(pipe_results)  # 统计成功操作的数量
                total_processed += len(keys)
                print(f"已处理 {total_processed} 个 key... (本次成功移除过期时间: {persisted_count})")

            # 短暂睡眠避免过度占用 CPU
            time.sleep(0.01)

        print(f"处理完成！总共处理了 {total_processed} 个 key。")

    except redis.ConnectionError:
        print("错误：无法连接到 Redis 服务器。请检查地址、端口和网络连接。")
    except redis.AuthenticationError:
        print("错误：认证失败。请检查密码。")
    except Exception as e:
        print(f"发生未知错误: {e}")


if __name__ == "__main__":
    # 配置你的 Redis 连接参数
    REDIS_HOST = '10.0.0.21'
    REDIS_PORT = 6379
    REDIS_DB = 0

    # 执行脚本
    persist_all_keys(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)