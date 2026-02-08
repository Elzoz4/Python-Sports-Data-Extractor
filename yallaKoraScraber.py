#استدعاء المكتبات 
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
import csv
import requests
import random
#

# creat scraper class
class KoraScraper:
    def __init__(self,date):
        self.date=date
        self.url=f"https://www.yallakora.com/match-center/?date={date}"
        self.fake=UserAgent()
        self.user=self.fake.random
        self.header={"User-Agent":f"{self.user}"}
    def Enter_to_Web(self):
        page=requests.get(url=self.url,headers=self.header)
        if page.status_code ==200:
            print("Sucess To Enter ✅")
            self.soup=BeautifulSoup(page.content,"html.parser")
        else:
            print("Fail To Enter ❌")
            self.soup=None
    def Take_data(self):
        Mathc_Details = []
        if self.soup:
            all_Matches = self.soup.find_all('div', {'class': 'matchCard'})
            for card in all_Matches:
                # 1. اسم البطولة
                champion_Title = card.find('div', {'class': 'title'}).find('h2').text.strip()
                
                # 2. كل الماتشات جوه البطولة دي (غالباً بتبقى جوه li أو صفوف محددة)
                # بدل اللوبات الكتير، ممكن تستهدف الـ teamsData مباشرة جوه الكارد
                all_teams_data = card.find_all('div', {'class': 'teamsData'})
                
                for match in all_teams_data:
                    team_a = match.find('div', {'class': 'teamA'}).find('p').text.strip()
                    team_b = match.find('div', {'class': 'teamB'}).find('p').text.strip()
                    
                    # بدل اللوب على النتائج، ادمجهم فوراً
                    scores = match.find('div', {'class': 'MResult'}).find_all('span', {'class': 'score'})
                    full_result = f"{scores[0].text.strip()} - {scores[1].text.strip()}"
                    
                    Mathc_Details.append({
                        "البطوله": champion_Title,
                        "الفريق الأول": team_a,
                        "الفريق الثاني": team_b,
                        "النتيجه": full_result
                    })
            return Mathc_Details
                                     
                                     

                         
    def Save_To_File(self,Data):

        if Data:
           with open("YallaKora.csv",'w',encoding='utf-8-sig',newline='') as f:
             field_Rows=['البطوله','الفريق الأول','الفريق الثاني','النتيجه']
             writers=csv.DictWriter(f,fieldnames=field_Rows)
             writers.writeheader()
             writers.writerows(Data)
             print(f"✅ Done! Saved {len(Data)} matches to YallaKora.csv")
        else:
            print("⚠️ No data found to save.")

                     

        


date=input("Please Enter your date following this rule mm/dd/yyyy :")
My_scraber=KoraScraper(date)
My_Page=My_scraber.Enter_to_Web()
Take_content=My_scraber.Take_data()
Save_Data=My_scraber.Save_To_File(Take_content)
