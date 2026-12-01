from collections import defaultdict

if __name__ == "__main__":
    with open("tests/day_01/test_input_1.txt") as f: 
        count = defaultdict(int)
        for num in f.readlines():
            cleaned_num = num.strip()
            count[cleaned_num] = count[cleaned_num] +1
            
        # desc = [[k,v] for k, v in sorted(count.items(), key=lambda item: item[1], reverse=True)]
        # print(desc)
        # top_3 = [int(x[0]) for x in desc[:3]]

        asc = [[k,v] for k, v in sorted(count.items(), key=lambda item: item[1])]
        print(asc)
        top_3 = [int(x[0]) for x in asc[:3]]
        print(top_3)
        print(top_3[0] * top_3[1] * top_3[2])
        
