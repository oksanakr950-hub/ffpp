import requests

res_parse_list = []
response = requests.get("https://porsche.ua/model/911-cabriolet")

response_text = response.text

response_parse = response_text.split("<strong>")

for parse_elem_1 in response_parse:
    if parse_elem_1.startswith("9"):
        # print(parse_elem_1)
        for parse_elem_2 in parse_elem_1.split("</strong>"):
            # print(parse_elem_2)
            if parse_elem_2.startswith("9") and parse_elem_2[0].isdigit():
                # print(parse_elem_2)
                res_parse_list.append(parse_elem_2)


cabriolet = res_parse_list[1]
print("911 Carrera S Cabriolet коштує", cabriolet, "UAH")

def func():
    wage = int(input("Ваша зарплата на місяць - "))
    percent = int(input("Відсоток який ви витрачаєте - "))
    money = wage - (percent / 100 * wage)
    cabrioletprice = int(cabriolet.replace(" ", ""))
    print("Залишок -", money, "UAH")
    years = cabrioletprice / money / 12
    print("Щоб заробити на цю машину вам потрібно", round(years, 2), "років")

func()