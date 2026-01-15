from matplotlib import pyplot as plt

plt.style.use('fivethirtyeight')

axis_x=[2,4,6,8,10,12,13,15,18,23,34,45]
axis_y=[3,5,7,9,11,13,15,24,29,21,27,35]



a_y=[4,6,8,10,12,14,16,25,30,22,28,36]

plt.title("Sample Plot")
plt.xlabel('Salary')
plt.ylabel('Age')

plt.plot(axis_x,axis_y,'k-.',marker='.',label='Employee-1')
plt.plot(axis_x,a_y,'b',marker='o',label='Employee-2')

plt.grid(True)
plt.legend()
plt.show()  