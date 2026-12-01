print("=======================================================")
print("career guidance system")
print("=======================================================")

print("\n Answer the following questions with Yes or No. \n")

code=input("Do you like coding: ")
math=input("Do you like mathemetics: ")
bio=input("Do you like biology: ")
draw=input("Do you like drawing: ")

if code=='yes' and math=='yes' and draw=='yes'and bio=='no':
    print("suggested career : software engineer/computer scientist.")
elif code=='no' and math=='no' and draw=='no'and bio=='no':
    print("suggested career : explore your interests and career options further.")
elif draw=='yes' and code=='no' and math=='no'and bio=='no':
    print("suggested career : graphic designer/animator")
elif bio=='yes' and code=='no' and math=='no' and draw=='no':
    print("suggested career : pharmacist/nurse")
elif bio=='yes' and code=='no' and math=='no' and draw=='yes':
    print("suggested career : medical illustrator/healthcare educator.")
elif bio=='no'and code=='no' and math=='yes'and draw=='no':
    print("suggested career : engineer/data analyst.")
elif bio=='no' and code=='no' and math=='yes' and draw=='yes':
    print("suggested career : architect.")
elif bio=='yes' and code=='no' and math=='yes' and draw=='no':
    print("suggested career : doctor.")
elif bio=='yes' and code=='no' and  math=='yes' and draw=='yes':
    print("suggested career : medical illustrator/biomedical designer.")
elif bio=='no' and code=='yes' and math=='no' and draw=='no':
    print("suggested career : programmer/web developer.")
elif bio=='yes' and code=='yes' and math=='no' and draw=='no':
    print("suggested career : health app developer.")
elif bio=='yes' and code=='yes' and math=='no' and draw=='yes':
    print("suggested career : medical illustrator.")
elif bio=='no' and code=='yes'and math=='yes'and draw=='no':
    print("suggested career : softhware engineer / computer scientist.")
elif bio=='no'and code=='yes' and math=='yes' and draw=='yes':
    print("suggested career : UI engineer / game developer.")
elif bio=='yes' and code=='yes' and math=='yes'and draw=='no':
    print("suggested career : bioinformatics scientist.")
elif bio=='yes' and code=='yes'and math=='yes' and draw=='yes':
    print("suggested career : biomedical software engineer/medicaltechnology specialist.")


print("\n thank you for using career guidance system.")













