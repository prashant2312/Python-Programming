# question - 01
name=input("Enter your name: ")
print(name,"Good Afternoon")

# question - 02
from datetime import date
letter='''Dear <|NAME|>,
You are selected!

Date: <|DATE|>'''
letter=letter.replace("<|NAME|>",name)
letter=letter.replace("<|DATE|>",date.today().strftime("%d-%m-%Y"))
print(letter)


# question - 03
st='''This is a string with   double   spaces'''
double_space=st.find("  ")
print(double_space)

# question - 04
st=st.replace("  ", " ")
print(st)

# question - 05
letter="Dear Prashant Joshi,\n\t This python course is nice.\n Thanks and regrads,\n\t\t Harry"
print(letter)