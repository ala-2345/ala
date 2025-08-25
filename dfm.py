import matplotlib.pyplot as plt

x = [10 , 12 , 8 ,15, 11 , 14]
c = ["red" , "green" , "yellow", "purple" , "pink" , "blue"]
l = ["a" , "b" , "c" , "d" , "e" ,"f"]
e = [0 ,0.2 , 0 , 0 , 0 , 0]
plt.pie(x , colors=c , labels=l , explode=e , autopct="%.2f%%")
plt.show()
