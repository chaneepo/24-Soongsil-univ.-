from flask import Flask, render_template, request
import csv

app = Flask(__name__)

# CSV 파일을 읽어서 리스트로 변환
def read_csv(file_path):
    items = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            items.append(row)
    return items

# CSV 파일 읽음
items = read_csv('myproject/meta_drug_list.csv')

# 메인 페이지
@app.route('/')
def index():
    return render_template('index.html')

# 검색 결과 페이지
@app.route('/search')
def search():
    query = request.args.get('query')
    results = [item for item in items if query in item['itemName']] if query else []
    return render_template('search.html', query=query, results=results)

# 카테고리 페이지
@app.route('/category/<category_name>')
def category(category_name):
    category_items = [item for item in items if item['category'] == category_name]
    return render_template('category.html', category_name=category_name, items=category_items)

# 단일 약품 정보 라우트(카테고리에 있는 약품을 클릭하면 나오는 페이지)
@app.route('/drug/<item_name>')
def drug(item_name):
    drug_item = next((item for item in items if item['itemName'] == item_name), None)
    return render_template('drug.html', item=drug_item)

if __name__ == '__main__':
    app.run(debug=True)