def convert_units(value, conversion_type):
    if conversion_type == "C2F":
        result = (value * 9/5) + 32
        print(f"{value}ºc = {result}ºF")
    elif conversion_type == "F2C":
        result = (value * 5/9) - 32
        print(f"{value}ºF = {result}ºC")        
    elif conversion_type == "M2F":
        result = value * 3.28084
        print(f"{value} meter = {result} feet")
    elif conversion_type =="F2M":
        result = value/3.28084
        print(f"{value} feet = {result} meter")
    else:
                print("Invalid conversion type! Use: C2F, F2C, M2F, or F2M.")    


print("Simple Unit Converter")
print("Conversion options: C2F, F2C, M2F, F2M")
                
conversion_type = input("Enter conversion type (e.g., C2F): ")
value = float(input("Enter the value: "))

convert_units(value, conversion_type)                        
        
