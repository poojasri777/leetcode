class Solution(object):
    def calPoints(self, o):
        st=[]
        for i in o:
            if i=="C":
                st.pop()
            elif i=="D":
                st.append(st[-1]*2)
            elif i=="+":
                st.append(st[-1]+st[-2])
            else:
                st.append(int(i))
        return sum(st)
        
        