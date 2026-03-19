from fastapi import APIRouter, HTTPException

from app.models.character import CharacterResponse

router = APIRouter()

# 生字資料庫（可擴充為 DB 或 JSON 檔）
CHARACTER_DATA: dict[str, dict] = {
    "勇敢": {
        "word": "勇敢",
        "pinyin": "yǒng gǎn",
        "teacher_tip": "當你感到害怕，但還是願意去做正確的事，就是勇敢。",
        "sentences": [
            "小明「勇敢」地向受傷的小貓伸出援手。",
            "即使天黑了，我也要「勇敢」地走回家。",
        ],
        "image_url": "https://cdn.pixabay.com/photo/2016/11/29/05/45/child-1867468_640.jpg",
    },
    "認真": {
        "word": "認真",
        "pinyin": "rèn zhēn",
        "teacher_tip": "專心做好每一件事，不馬虎，就是認真。",
        "sentences": [
            "妹妹「認真」地寫作業。",
            "我們要「認真」聽老師上課。",
        ],
        "image_url": "https://cdn.pixabay.com/photo/2015/07/31/11/45/library-868062_640.jpg",
    },
    "友愛": {
        "word": "友愛",
        "pinyin": "yǒu ài",
        "teacher_tip": "對朋友和同學友善、互相幫助，就是友愛。",
        "sentences": [
            "我們班同學都很「友愛」。",
            "「友愛」讓大家成為好朋友。",
        ],
        "image_url": "https://cdn.pixabay.com/photo/2017/06/20/08/30/children-2422444_640.jpg",
    },
    "快樂": {
        "word": "快樂",
        "pinyin": "kuài lè",
        "teacher_tip": "心裡感到開心、滿足，就是快樂。",
        "sentences": [
            "和同學一起玩真「快樂」。",
            "幫助別人會讓自己更「快樂」。",
        ],
        "image_url": "https://cdn.pixabay.com/photo/2014/12/16/22/25/child-570917_640.jpg",
    },
    "太陽": {
        "word": "太陽",
        "pinyin": "tài yáng",
        "teacher_tip": "天上發光發熱的星球，給我們光和溫暖。",
        "sentences": [
            "「太陽」從東邊升起。",
            "晴天時「太陽」很大。",
        ],
        "image_url": "https://cdn.pixabay.com/photo/2013/07/18/10/57/sun-163428_640.jpg",
    },
}


@router.get("/character", response_model=CharacterResponse)
def get_character(word: str = ""):
    """依關鍵字查詢生字（支援單字或詞）。"""
    if not word or not word.strip():
        # 預設顯示「勇敢」
        word = "勇敢"
    word = word.strip()
    if word not in CHARACTER_DATA:
        raise HTTPException(
            status_code=404,
            detail=f"找不到生字「{word}」。目前支援：{', '.join(CHARACTER_DATA.keys())}",
        )
    return CharacterResponse(**CHARACTER_DATA[word])
