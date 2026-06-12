from flask import Flask, render_template, abort

app = Flask(__name__)

# 국립공주대학교 역사박물관 소장유물 데이터베이스 (가상)
RELICS_DATABASE = {
    "18-1": {
        "id": "18-1",
        "category": "와당류 (수막새)",
        "name": "8엽연화문와당 (八葉蓮花紋瓦當)",
        "period": "백제",
        "color": "연화색 (흑색이 약간 보임)",
        "clay": "고운편이며 다량의 모래 포함 됨",
        "pattern": "8엽 연화문이 중앙에 자리 잡고 있음, 가장자리 약간 파손됨, 연자 7과",
        "dimensions": "지름 15.5cm, 두께 3.4cm",
        "desc": "본 유물은 백제 시대의 전형적인 기와 문양인 8개의 연꽃잎(8엽 연화문) 디자인이 새겨진 수막새 기와입니다. 중앙의 동그란 자방 부분에는 7개의 연자(씨앗)가 부드러운 볼륨감으로 조각되어 있습니다. 테두리(주연) 일부가 마모되거나 깨진 손상 흔적이 관찰되며, 태토는 모래 알갱이가 다량 섞여 있는 고운 찰흙을 구워 만들어 백제 와당의 기법 연구에 중요한 사료입니다.",
        "image": "roof_tile.png"
    },
    "81": {
        "id": "81",
        "category": "도자기류",
        "name": "청자 주전자 (靑瓷酒煎子)",
        "period": "고려시대 추정",
        "color": "녹청색의 유약",
        "clay": "치밀한 청자 태토, 평저(평평한 바닥)",
        "pattern": "난(卵)형 몸체, 긴 주둥이, 유실된 손잡이 접합 흔적, 아주 좁은 구연부와 뚜껑받침",
        "dimensions": "굽지름 9.6cm, 높이 16.1cm, 구경 3.27cm",
        "desc": "본 유물은 고려 시대에 제작된 녹청색 유약의 도자기 주전자입니다. 몸통은 우아한 달걀 형태(난형)를 띠며, 앞쪽으로 길게 뻗어나간 주둥이가 특징입니다. 몸통 뒷부분에는 원래 들고 따르기 위한 손잡이가 부착되어 있었으나 떨어져 나가 현재는 거친 탈락부 접합 흔적만 확인됩니다. 입구(구연부)는 뚜껑을 덮을 수 있도록 매우 좁고 턱이 진 형태를 하고 있으며, 바닥은 평평하게 마무리된 평저 굽입니다.",
        "image": "celadon_teapot.png"
    }
}

@app.route('/')
def index():
    # 메인 페이지에는 대표 유물 리스트 전달
    return render_template('index.html', relics=RELICS_DATABASE)

@app.route('/list')
def list_relics():
    # 목록 페이지
    return render_template('list.html', relics=RELICS_DATABASE)

@app.route('/detail/<relic_id>')
def detail_relic(relic_id):
    # 상세 페이지 (유물 정보 매칭)
    relic = RELICS_DATABASE.get(relic_id)
    if not relic:
        abort(404)
    return render_template('detail.html', relic=relic, all_relics=RELICS_DATABASE)

if __name__ == '__main__':
    # 로컬 개발 서버 구동 (포트 5000)
    app.run(debug=True, port=5000)
