
class replacing_numbers_with_alphabets:
    define_list = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

    user = input("Enter a string where in odd place numbers are to be added by you: ")
    in_string = 0
    new_string = ""
    for i in user:
        if i in define_list:
            if i not in new_string:
                in_string +=1
                new_string += i
            else:
                continue
            
        else:
            if i not in define_list:
                new_string += define_list[in_string]
                in_string +=1
            else:
                continue

    print(new_string)

print(replacing_numbers_with_alphabets)






       
