

import requests
import json

# 定义我们将要请求的基础URL
BASE_URL = 'https://jsonplaceholder.typicode.com'

# 定义通用的HTTP Headers
# headers是一个字典，你可以在这里定义所有请求都需要共用的头部信息
# 'Content-Type': 'application/json' 是RESTful API中非常常见的一个header，
# 它告诉服务器我们发送的数据是JSON格式。
COMMON_HEADERS = {
    'Content-Type': 'application/json; charset=utf-8',
    'User-Agent': 'MyPythonScript/1.0',
    'X-Custom-Header': 'HelloFromPython' # 自定义一个Header
}

def get_all_posts():
    """演示 GET 请求：获取所有文章列表"""
    print("--- 1. 演示 GET 请求 ---")
    try:
        response = requests.get(f"{BASE_URL}/posts", headers=COMMON_HEADERS)
        
        # 检查响应状态码，200代表成功
        if response.status_code == 200:
            print("GET 请求成功！")
            posts = response.json() # .json() 会自动将响应的JSON字符串解码为Python字典或列表
            print(f"获取到 {len(posts)} 篇文章，这里显示前2篇：")
            print(json.dumps(posts[:2], indent=2, ensure_ascii=False)) # 美化打印JSON
        else:
            print(f"GET 请求失败，状态码: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"请求发生异常: {e}")
    print("-" * 30 + "\n")

def create_new_post():
    """演示 POST 请求：创建一篇新文章"""
    print("--- 2. 演示 POST 请求 ---")
    # 准备要发送的数据（payload）
    new_post_data = {
        'title': '我的新文章',
        'body': '这是用Python requests库创建的内容。',
        'userId': 1
    }
    try:
        # 对于POST/PUT请求，我们使用 `data` 参数来传递请求体。
        # requests库会自动将字典转换为JSON字符串（如果header是application/json）
        # 但更严谨的做法是手动转换，使用 json.dumps()
        response = requests.post(
            f"{BASE_URL}/posts", 
            headers=COMMON_HEADERS, 
            data=json.dumps(new_post_data)
        )
        
        # POST成功创建资源后，通常返回的状态码是 201 (Created)
        if response.status_code == 201:
            print("POST 请求成功，新文章已创建！")
            created_post = response.json()
            print("服务器返回的新文章信息:")
            print(json.dumps(created_post, indent=2, ensure_ascii=False))
            return created_post.get('id') # 返回新创建文章的ID，以便后续操作
        else:
            print(f"POST 请求失败，状态码: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"请求发生异常: {e}")
    print("-" * 30 + "\n")
    return None

def update_post(post_id):
    """演示 PUT 请求：更新一篇已存在的文章"""
    if not post_id:
        print("没有文章ID，跳过PUT演示")
        return
    print(f"--- 3. 演示 PUT 请求 (更新ID: {post_id}) ---")
    updated_post_data = {
        'id': post_id,
        'title': '文章标题已更新',
        'body': '文章内容也通过PUT请求更新了。',
        'userId': 1
    }
    try:
        response = requests.put(
            f"{BASE_URL}/posts/{post_id}", 
            headers=COMMON_HEADERS, 
            data=json.dumps(updated_post_data)
        )
        
        # PUT成功更新后，状态码通常是 200 (OK)
        if response.status_code == 200:
            print("PUT 请求成功，文章已更新！")
            print("服务器返回的更新后文章信息:")
            print(json.dumps(response.json(), indent=2, ensure_ascii=False))
        else:
            print(f"PUT 请求失败，状态码: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"请求发生异常: {e}")
    print("-" * 30 + "\n")

def delete_post(post_id):
    """演示 DELETE 请求：删除一篇文章"""
    if not post_id:
        print("没有文章ID，跳过DELETE演示")
        return
    print(f"--- 4. 演示 DELETE 请求 (删除ID: {post_id}) ---")
    try:
        response = requests.delete(f"{BASE_URL}/posts/{post_id}", headers=COMMON_HEADERS)
        
        # DELETE成功后，状态码通常是 200 (OK)，且响应体为空
        if response.status_code == 200:
            print(f"DELETE 请求成功，ID为 {post_id} 的文章已删除！")
            print(f"响应体: {response.text}") # 通常为空
        else:
            print(f"DELETE 请求失败，状态码: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"请求发生异常: {e}")
    print("-" * 30 + "\n")


if __name__ == "__main__":
    get_all_posts()
    new_id = create_new_post()
    update_post(new_id)
    delete_post(new_id)

