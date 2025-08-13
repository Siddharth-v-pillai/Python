def count_freq(list):
    freq_dict={}
    for i in list:
        if i in freq_dict:
            freq_dict[i]+=1
        else:
            freq_dict[i]=1
    return freq_dict
my_list=[1,1,2,3,4,2,3,3,3]
frequencies=count_freq(my_list)
print(frequencies)