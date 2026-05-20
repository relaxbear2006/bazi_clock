import os
import tkinter as tk
import datetime
from lunar_python import Solar

# 強制輸出到本機桌面螢幕 (解決 SSH 執行沒有畫面的問題)
os.environ["DISPLAY"] = ":0" 

# ==========================================
# 1. 核心資料庫與五行設定
# ==========================================
def get_wuxing_color(char):
    """輸入天干或地支，回傳對應的五行高對比色碼"""
    colors = {
        "木": "#4CAF50", "火": "#FF5252", "土": "#BCAAA4", 
        "金": "#FFD700", "水": "#448AFF"
    }
    wuxing_map = {
        "甲": "木", "乙": "木", "寅": "木", "卯": "木", 
        "丙": "火", "丁": "火", "巳": "火", "午": "火", 
        "戊": "土", "己": "土", "辰": "土", "戌": "土", "丑": "土", "未": "土", 
        "庚": "金", "辛": "金", "申": "金", "酉": "金", 
        "壬": "水", "癸": "水", "亥": "水", "子": "水"
    }
    return colors.get(wuxing_map.get(char, ""), "#FFFFFF")

# 六十甲子日柱五行強弱資料庫
JIAZI_DICT = {
    '甲子':'水重，木次。癸水得祿，甲坐沐浴。','乙丑':'木重，土次之。丑為己土之墓，且受乙木之克。','丙寅':'丙火強，木之氣洩於火。','丁卯':'木氣較強，丁火根弱。','戊辰':'土強，戊根於冠帶。','己巳':'土強，己根於帝旺。','庚午':'火強，土次之，金無力。','辛未':'土強金弱，燥土不能生乾金。','壬申':'水強，壬水長生，根強；金洩於水。','癸酉':'金強水弱；癸水病地，洩金之力不足。','甲戌':'土強，木次之；木無根不能克戌土。','乙亥':'水強，木次之；乙木死地不足以洩水。','丙子':'水強，火無力。','丁丑':'土強，火無力，丁之氣洩於土。','戊寅':'戊土長生，干出透出，最強。','己卯':'木強，土無力。','庚辰':'魁罡，濕土生金，雖居養地亦強。','辛巳':'火土之氣強，庚金長生有力。','壬午':'火土強，水無力。','癸未':'土強，水無力。','甲申':'金強，水次之，木絕地無力。','乙酉':'金強，乙居絕地。','丙戌':'丙火生土，土強火弱。','丁亥':'水強，木次之，火無力。','戊子':'水強，土無力。','己丑':'土強，金次之。','庚寅':'木強，火次之，金無力。','辛卯':'木強，金無力。','壬辰':'土較強，水次之，木又次之。','癸巳':'火強，土次之，金又次之。','甲午':'火最強，木受洩無力。','乙未':'木強，土次之，火又次之。','丙申':'金強，水次之，丙火無力。','丁酉':'金強，丁火長生於酉，有氣。','戊戌':'土強，火次之，金又次之。','己亥':'水強，木次之，己土無力。','庚子':'水強，金之氣洩於水，無力。','辛丑':'金強，土之氣洩於金。','壬寅':'木有力，火次之，土又次之。','癸卯':'木有力，水無力。','甲辰':'木居衰位，但有氣制土，故木較強。','乙巳':'火有力，木無力。','丙午':'火強。','丁未':'火土兩強。','戊申':'金強，水次之，土被旺洩無力。','己酉':'金強，土無力。','庚戌':'魁罡。金有餘氣，金強，土次之。','辛亥':'水強，金無力。','壬子':'水強。','癸丑':'水強，土次之。','甲寅':'木強，火次之，土受制甚弱。','乙卯':'木強。','丙辰':'土強，火雖冠帶於辰，但其氣洩於土。','丁巳':'火強。','戊午':'土強，透出之故；火次之。','己未':'土強。','庚申':'金強，水次之。','辛酉':'金強。','壬戌':'土強，壬水冠帶於戌亦有氣。','癸亥':'水強，木次之'
}

def get_accurate_bazi():
    """計算西曆、農曆與精確八字"""
    now = datetime.datetime.now()
    solar = Solar.fromYmdHms(now.year, now.month, now.day, now.hour, now.minute, now.second)
    lunar = solar.getLunar()
    ba_zi = lunar.getEightChar()
    
    # 格式化日期時間 (不顯示秒，避免一小時才更新一次看起來像卡住)
    gregorian_str = now.strftime("%Y年%m月%d日 %H:%M")
    lunar_str = f"農曆 {lunar.getYearInGanZhi()}年 {lunar.getMonthInChinese()}月{lunar.getDayInChinese()}"
    
    bazi_data = {
        "year": (ba_zi.getYearGan(), ba_zi.getYearZhi()),
        "month": (ba_zi.getMonthGan(), ba_zi.getMonthZhi()),
        "day": (ba_zi.getDayGan(), ba_zi.getDayZhi()),
        "hour": (ba_zi.getTimeGan(), ba_zi.getTimeZhi())
    }
    return gregorian_str, lunar_str, bazi_data

# ==========================================
# 2. 圖形化介面與排版
# ==========================================
class BaziApp:
    def __init__(self, root):
        self.root = root
        
        # 全螢幕、黑底、隱藏游標
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="black")
        self.root.config(cursor="none")
        
        # 綁定離開事件：按 Esc 鍵 或 點擊滑鼠左鍵 即可關閉程式
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.root.bind("<Button-1>", lambda e: self.root.destroy())
        
        # 獲取螢幕尺寸
        self.w = self.root.winfo_screenwidth()
        self.h = self.root.winfo_screenheight()
        
        self.canvas = tk.Canvas(root, width=self.w, height=self.h, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        self.update_display()

    def update_display(self):
        self.canvas.delete("all")
        gregorian_str, lunar_str, bazi_data = get_accurate_bazi()
        
        # --- 字體大小設定 ---
        font_time = ("sans-serif", int(self.h * 0.08))
        font_lunar = ("sans-serif", int(self.h * 0.06))
        font_title = ("sans-serif", int(self.h * 0.05))
        font_bazi = ("sans-serif", int(self.h * 0.12), "bold")
        font_text = ("sans-serif", int(self.h * 0.055))
        
        # --- 頂部：西曆與農曆 ---
        self.canvas.create_text(self.w / 2, self.h * 0.08, text=gregorian_str, font=font_time, fill="#FFFFFF")
        self.canvas.create_text(self.w / 2, self.h * 0.16, text=lunar_str, font=font_lunar, fill="#FFD700")
        
        # --- 中部：八字四柱排版 ---
        step_x = self.w / 5
        pillars = [
            {"title": "時柱", "data": bazi_data["hour"], "x": step_x * 1},
            {"title": "日柱", "data": bazi_data["day"], "x": step_x * 2},
            {"title": "月柱", "data": bazi_data["month"], "x": step_x * 3},
            {"title": "年柱", "data": bazi_data["year"], "x": step_x * 4}
        ]
        
        y_title = self.h * 0.28
        y_stem = self.h * 0.42
        y_branch = self.h * 0.58
        
        for pillar in pillars:
            x = pillar["x"]
            stem, branch = pillar["data"][0], pillar["data"][1]
            
            self.canvas.create_text(x, y_title, text=pillar["title"], font=font_title, fill="#999999")
            self.canvas.create_text(x, y_stem, text=stem, font=font_bazi, fill=get_wuxing_color(stem))
            self.canvas.create_text(x, y_branch, text=branch, font=font_bazi, fill=get_wuxing_color(branch))
            
        # --- 底部：日柱五行強弱解析 ---
        day_pillar_str = bazi_data["day"][0] + bazi_data["day"][1]
        analysis_text = JIAZI_DICT.get(day_pillar_str, "暫無解析資料。")
        
        line_y = self.h * 0.68
        self.canvas.create_line(20, line_y, self.w - 20, line_y, fill="#333333")
        
        self.canvas.create_text(self.w / 2, self.h * 0.76, text=f"【今日日柱：{day_pillar_str}】", font=font_text, fill="#AAAAAA")
        self.canvas.create_text(
            self.w / 2, self.h * 0.88, 
            text=analysis_text, 
            font=font_text, 
            fill="#FFFFFF", 
            width=self.w - 20, # 自動換行
            justify="center"
        )
            
        # 依照你的要求，設定每 3,600,000 毫秒 (1 小時) 更新一次畫面
        self.root.after(3600000, self.update_display)

if __name__ == "__main__":
    root = tk.Tk()
    app = BaziApp(root)
    root.mainloop()