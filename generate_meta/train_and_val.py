import random

# 定义文件名范围
start_number = 0
end_number = 1199

# 生成文件名列表
all_filenames = [f"{i:05d}.png" for i in range(start_number, end_number + 1)]

# 随机选择2100个文件名并按大小顺序排列，用sorted函数来按大小顺序排序
selected_filenames = sorted(random.sample(all_filenames, 600))

# 将文件名分为两组
first_batch = selected_filenames
second_batch = sorted(list(set(all_filenames) - set(selected_filenames)))

# 写入第一个记事本
with open('../data/m3fd/meta/train.txt', 'w') as file_1:
    for filename in first_batch:
        file_1.write(filename + '\n')

# 写入第二个记事本
with open('../data/m3fd/meta/val.txt', 'w') as file_2:
    for filename in second_batch:
        file_2.write(filename + '\n')

with open('../data/m3fd/meta/pred.txt', 'w') as file_3:
    for filename in all_filenames:
        file_3.write(filename + '\n')