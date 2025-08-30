import json
import random
import argparse
import os

def generate_random_data(num_providers, num_requesters):
    # 生成 providers 数据
    providers = {
        "prices": [round(random.uniform(1.0, 1.5), 1) for _ in range(num_providers)],
        "amounts": [random.randint(100, 300) for _ in range(num_providers)],
        "reputations": [round(random.uniform(0.4, 1.0), 1) for _ in range(num_providers)],
        "costs": [round(random.uniform(0.1, 0.5), 1) for _ in range(num_providers)]
    }

    # 生成 requesters 数据
    requesters = {
        "lambda1s": [random.randint(10, 20) for _ in range(num_requesters)],
        "lambda2s": [round(random.uniform(1.0, 2.0), 1) for _ in range(num_requesters)],
        "sensitivities": [round(random.uniform(0.4, 1.0), 1) for _ in range(num_requesters)]
    }

    # 将数据组合成最终的 JSON 结构
    data = {
        "providers": providers,
        "requesters": requesters
    }

    return data

def main():
    # 创建命令行参数解析器
    parser = argparse.ArgumentParser(description="Generate random JSON data for providers and requesters.")
    parser.add_argument("--num_providers", type=int, required=True, help="Number of providers to generate.")
    parser.add_argument("--num_requesters", type=int, required=True, help="Number of requesters to generate.")
    parser.add_argument("--output_file", type=str, required=True, help="Output JSON file path.")
    
    # 解析命令行参数
    args = parser.parse_args()

    # 获取参数值
    num_providers = args.num_providers
    num_requesters = args.num_requesters
    output_file = args.output_file

    # 确保输出路径的目录存在
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # 生成数据
    data = generate_random_data(num_providers, num_requesters)

    # 将数据写入 JSON 文件
    with open(output_file, "w") as json_file:
        json.dump(data, json_file, indent=4)

    print(f"JSON 文件已生成：{output_file}")

if __name__ == "__main__":
    main()
