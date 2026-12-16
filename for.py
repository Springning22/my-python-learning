for x in []:           # 空列表循环0次 列表有几个元素就循环几次
    print("空列表")
print("结束")

for x in [7]:          # 列表中有一个元素 循环一次
     print(x)
print("结束")


temperatures = [37.0, 38.8, 37.2, 40.0]
for t in temperatures:
    if t > 37.3:
         print(t)
    # else:                     #加上这俩行效果是不一样的
    #     print("没有")



