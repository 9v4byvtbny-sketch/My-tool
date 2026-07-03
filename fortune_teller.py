#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
算命程式 - Fortune Teller
一個有趣的命運預測工具
"""

import random
from datetime import datetime


class FortuneTeller:
    """算命師類別"""
    
    def __init__(self):
        """初始化算命師"""
        # 命運類型
        self.fortunes = [
            "大吉",
            "中吉",
            "小吉",
            "吉",
            "半吉",
            "末吉",
            "末小吉",
            "凶",
            "小凶",
            "中凶",
            "大凶"
        ]
        
        # 十二星座
        self.zodiac_signs = [
            "白羊座", "金牛座", "雙子座", "巨蟹座",
            "獅子座", "處女座", "天秤座", "天蠍座",
            "射手座", "摩羯座", "水瓶座", "雙魚座"
        ]
        
        # 運勢建議
        self.suggestions = [
            "今天你會有意想不到的收獲",
            "保持耐心，好事即將到來",
            "多與朋友交流，會有新的機遇",
            "今天不適合做重大決定",
            "幸運色：紅色，帶來好運",
            "多喝水，保持積極心態",
            "今天適合休息和反思",
            "財運不錯，可以小額投資",
            "感情運勢上升，珍惜身邊人",
            "工作會有新的挑戰，加油！"
        ]
        
        # 運勢指數
        self.luck_factors = [
            "愛情指數", "事業指數", "健康指數",
            "財運指數", "學運指數"
        ]
    
    def get_birthdate_zodiac(self, month, day):
        """根據生日月日獲取星座"""
        zodiac_dates = [
            (3, 21, "白羊座"), (4, 20, "金牛座"), (5, 21, "雙子座"),
            (6, 21, "巨蟹座"), (7, 23, "獅子座"), (8, 23, "處女座"),
            (9, 23, "天秤座"), (10, 23, "天蠍座"), (11, 22, "射手座"),
            (12, 22, "摩羯座"), (1, 20, "水瓶座"), (2, 19, "雙魚座")
        ]
        
        for m, d, sign in zodiac_dates:
            if (month == m and day >= d) or (month == (m % 12) + 1 and day < zodiac_dates[zodiac_dates.index((m, d, sign)) + 1][1] if zodiac_dates.index((m, d, sign)) < len(zodiac_dates) - 1 else True):
                return sign
        
        return random.choice(self.zodiac_signs)
    
    def fortune_tell(self, name):
        """為某人算命"""
        print(f"\n✨ 算命程式 ✨")
        print(f"{'='*50}")
        print(f"恭迎 {name} 大駕光臨！")
        print(f"{'='*50}\n")
        
        # 生成運勢
        fortune = random.choice(self.fortunes)
        print(f"🎱 今日運勢：{fortune}")
        
        # 運勢指數 (0-100)
        print(f"\n📊 運勢指數：")
        for factor in self.luck_factors:
            index = random.randint(40, 100)
            bar = "█" * (index // 10) + "░" * (10 - index // 10)
            print(f"  {factor}：{bar} {index}%")
        
        # 運勢建議
        advice = random.choice(self.suggestions)
        print(f"\n💡 今日忠告：{advice}")
        
        # 幸運數字
        lucky_numbers = random.sample(range(1, 50), 3)
        print(f"\n🍀 幸運數字：{', '.join(map(str, lucky_numbers))}")
        
        # 幸運時間
        lucky_hour = random.randint(0, 23)
        print(f"⏰ 幸運時間：{lucky_hour}:00 - {lucky_hour}:59")
        
        print(f"\n{'='*50}")
        print("預測完畢，祝你好運！🌟")
        print(f"{'='*50}\n")
    
    def daily_horoscope(self, zodiac_sign):
        """每日星座運勢"""
        if zodiac_sign not in self.zodiac_signs:
            print(f"❌ 不知道的星座：{zodiac_sign}")
            print(f"有效的星座：{', '.join(self.zodiac_signs)}")
            return
        
        print(f"\n✨ {zodiac_sign} 每日運勢 ✨")
        print(f"{'='*50}\n")
        
        # 星座運勢
        fortune = random.choice(self.fortunes)
        print(f"🎱 今日運勢：{fortune}")
        
        # 運勢詳解
        print(f"\n📖 運勢詳解：")
        print(f"  {random.choice(self.suggestions)}")
        print(f"  {random.choice(self.suggestions)}")
        
        # 星座指數
        print(f"\n📊 星座指數：")
        for factor in self.luck_factors:
            index = random.randint(30, 95)
            bar = "█" * (index // 10) + "░" * (10 - index // 10)
            print(f"  {factor}：{bar} {index}%")
        
        print(f"\n{'='*50}\n")
    
    def interactive_mode(self):
        """互動模式"""
        print("\n🌙 歡迎來到算命程式 🌙")
        print("="*50)
        
        while True:
            print("\n請選擇：")
            print("1. 為我算命（輸入名字）")
            print("2. 查看星座運勢")
            print("3. 隨機一卦")
            print("4. 退出")
            
            choice = input("\n請輸入選擇 (1-4)：").strip()
            
            if choice == "1":
                name = input("請輸入你的名字：").strip()
                if name:
                    self.fortune_tell(name)
                else:
                    print("❌ 名字不能為空")
            
            elif choice == "2":
                print("\n可選的星座：")
                for i, sign in enumerate(self.zodiac_signs, 1):
                    print(f"  {i}. {sign}", end="  ")
                    if i % 4 == 0:
                        print()
                print()
                
                sign_input = input("請輸入星座名字：").strip()
                self.daily_horoscope(sign_input)
            
            elif choice == "3":
                print("\n🎲 為你隨機一卦...")
                lucky_name = f"幸運者#{random.randint(1000, 9999)}"
                self.fortune_tell(lucky_name)
            
            elif choice == "4":
                print("\n👋 感謝使用，再見！")
                break
            
            else:
                print("❌ 無效選擇，請重試")


def main():
    """主函數"""
    teller = FortuneTeller()
    
    # 簡單演示
    print("🌟 算命程式演示 🌟\n")
    
    # 為 Alice 算命
    teller.fortune_tell("Alice")
    
    # 為獅子座查看運勢
    teller.daily_horoscope("獅子座")
    
    # 啟動互動模式
    print("\n" + "="*50)
    print("現在進入互動模式...")
    print("="*50)
    teller.interactive_mode()


if __name__ == "__main__":
    main()
