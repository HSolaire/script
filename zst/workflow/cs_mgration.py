import json


def distribute_score(total_score, num_questions):
    """
    将总分分配到指定数量的题目中，每题分数为整数且尽可能均分
    """
    base_score, remainder = divmod(total_score, num_questions)

    # 创建基础分数数组
    scores = [base_score] * num_questions

    # 将余数部分分配给前面的题目（每题多1分）
    for i in range(remainder):
        scores[i] += 1

    return scores


def main(data: list, exam_config: str) -> dict:
    """
        输入：卡片列表，考试配置
        生成：考试配置，卡片列表（新增排序号，分值）
    """

    order = 1
    res = {}
    exam_obj = json.loads(exam_config)
    cards = []

    data = list(filter(lambda item: item is not None and item != {}, data))
    choices = list(filter(lambda item: item["modelId"] == 1, data))
    judges = list(filter(lambda item: item["modelId"] == 2, data))
    blanks = list(filter(lambda item: item["modelId"] == 3, data))

    if len(choices) > 0:
        choice_score = exam_obj["choiceScore"]
        cs = distribute_score(choice_score, len(choices))
        for idx, item in enumerate(choices):  # 修复点
            item["order"] = order
            order = order + 1
            item["score"] = cs[idx]
            cards.append(item)

    if len(judges) > 0:
        judge_score = exam_obj["judgeScore"]
        js = distribute_score(judge_score, len(judges))
        for idx, item in enumerate(judges):  # 修复点
            item["order"] = order
            order = order + 1
            item["score"] = js[idx]
            cards.append(item)

    if len(blanks) > 0:
        blank_score = exam_obj["blankScore"]
        bs = distribute_score(blank_score, len(blanks))
        for idx, item in enumerate(blanks):  # 修复点
            item["order"] = order
            order = order + 1
            item["score"] = bs[idx]
            cards.append(item)

    res["examConfig"] = exam_obj
    res["cards"] = cards

    return {
        "res": json.dumps(res),
    }


if __name__ == "__main__":
    exam_config_data = """
        {\"duration\":60,\"totalQuestion\":20,\"totalScore\":100,\"choiceScore\":30,\"judgeScore\":30,\"blankScore\":40}
    """

    cards_data = [{
            "modelId": 1,
            "cardFlds": {
                "question": "大数据平台运维实训室建设的主要目的是什么？",
                "options": [
                    "提供理论课程教学",
                    "支撑大数据平台运维人才培养",
                    "提升教师的科研能力",
                    "增加学校的设备投资"
                ],
                "answer": [
                    "支撑大数据平台运维人才培养"
                ]
            }
        },
        {
            "modelId": 1,
            "cardFlds": {
                "question": "建立大数据平台运维实训室的主要目的是什么？",
                "options": [
                    "提高学生的理论知识",
                    "提升学生的实践能力",
                    "增加学校的招生人数",
                    "满足对大数据运维技术人才的需求"
                ],
                "answer": [
                    "提升学生的实践能力",
                    "满足对大数据运维技术人才的需求"
                ]
            }
        },
        {
            "modelId": 1,
            "cardFlds": {
                "question": "以下哪些因素支持大数据平台运维实训室的可行性？",
                "options": [
                    "技术成熟",
                    "政策支持",
                    "市场需求",
                    "组织保障",
                    "以上所有因素"
                ],
                "answer": [
                    "以上所有因素"
                ]
            }
        },
        {
            "modelId": 1,
            "cardFlds": {
                "question": "实训室项目的采购程序应遵循哪些规定？",
                "options": [
                    "只需遵循学校内部规定",
                    "应遵循国家有关规定",
                    "可以根据项目负责人自行决定",
                    "不需要任何规定"
                ],
                "answer": [
                    "应遵循国家有关规定"
                ]
            }
        },
        {
            "modelId": 1,
            "cardFlds": {
                "question": "学校如何确保实训室项目的投资效益？",
                "options": [
                    "通过增加项目预算",
                    "通过学校领导统筹安排和协调各部门",
                    "仅依靠外部评估机构",
                    "只在项目结束后评估效果"
                ],
                "answer": [
                    "通过学校领导统筹安排和协调各部门"
                ]
            }
        },
        {
            "modelId": 1,
            "cardFlds": {
                "question": "学校在实训室建设项目中提供哪些支持？",
                "options": [
                    "技术指导和培训",
                    "专项经费支持",
                    "设备采购",
                    "场地提供"
                ],
                "answer": [
                    "专项经费支持"
                ]
            }
        }]

    main(cards_data, exam_config_data)

