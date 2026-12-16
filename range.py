for i in range(4, 1):
    print(i)          # start为4 stop为1  空范围 不报错
print("结束")




# range(start,stop,step)
# start 开始
# stop 结尾（不取）
# step 每次增减的多少

for i in range(2, 10, 2):
    print(i)
print("----")               # 可做分割线

for i in range(5, 0, -1):
    print(i)
print("----")

for i in range(10, 1, -2):
    print(i)
print("----")



temperatures = [37.0, 38.8, 37.2, 40.0]
for t in temperatures:
    if t > 37.3:         # t为循环变量，每一轮会被下一个temperatures覆盖
        t = t + 1        # 当前temperatures加一，不是在统计数量
    print(t)



count = 0               # 设置count便于统计数量
temperatures = [37.0, 38.8, 37.2, 40.0]
for t in temperatures:
    if t > 37.3:
        count = count + 1    # 大于37.3的温度有几个？
print(count)                 # 输出结果

print('''

''')

count = 0
temperatures = [37.0, 38.8, 37.2, 40.0]
for t in temperatures:
    if t > 37.3:
        count = count + 1
    print(count)             # 在循环内部 显示的是每一次计算的累计值

print('''

''')

count = 0
temperatures = [38.1, 37.9, 36.9, 40.2]
for t in temperatures:
    if t > 37.3:
        count = count + 1
print(count)
# 第一轮t=38.1大于37.3 count=0+1=1
# 第二轮t也大于 count=1+1=2
# 第三轮t小于 count=2
# 第四轮t大于 count=2+1=3
# 这个就是中间省略过程
# 缩减到for循环里面 就是不省略过程 输出 1 2 2 3