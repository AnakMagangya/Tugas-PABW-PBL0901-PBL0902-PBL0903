from flask import Flask, jsonify, request
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('../DB-B.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = IntegerField()   # ✅ integer
    description = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "MS3 Server Ready"

# ---------------- READ & CREATE ----------------
class CAR(Resource):
    def get(self):
        rows = TBCarsWeb.select()    
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice,
                'description': row.description
            })
        return jsonify(datas)

    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice', type=int)
        parserData.add_argument('description')

        parserAmbilData = parserData.parse_args()

        car_simpan = TBCarsWeb.create(
            carname = parserAmbilData.get('carname'),
            carbrand = parserAmbilData.get('carbrand'), 
            carmodel = parserAmbilData.get('carmodel'),
            carprice = parserAmbilData.get('carprice'),
            description = parserAmbilData.get('description')
        )
        return jsonify({"message":"Data created successfully","id":car_simpan.id})

api.add_resource(CAR, '/cars/', endpoint="cars")

# ---------------- UPDATE ----------------
@app.route('/updatecarsave/MS3', methods=['POST'])
def updatecarsave_ms3():
    car_id = request.json.get('id')
    fName = request.json.get('carname')
    fBrand = request.json.get('carbrand')
    fModel = request.json.get('carmodel')
    fPrice = int(request.json.get('carprice'))
    fDescription = request.json.get('description')

    query = TBCarsWeb.update(
        carname=fName,
        carbrand=fBrand,
        carmodel=fModel,
        carprice=fPrice,
        description=fDescription
    ).where(TBCarsWeb.id == car_id)
    query.execute()

    return jsonify({"message": "Data updated successfully"})

# ---------------- DELETE ----------------
@app.route('/deletecarsave/MS3', methods=['POST'])
def deletecarsave_ms3():
    car_id = request.json.get('id')
    query = TBCarsWeb.delete().where(TBCarsWeb.id == car_id)
    query.execute()
    return jsonify({"message": "Data deleted successfully"})

# ---------------- SEARCH ----------------
@app.route('/searchcar', methods=['GET'])
def searchcar():
    keyword = request.args.get('keyword', '')
    rows = TBCarsWeb.select().where(
        (TBCarsWeb.carname.contains(keyword)) |
        (TBCarsWeb.carbrand.contains(keyword)) |
        (TBCarsWeb.carmodel.contains(keyword))
    )
    datas = []
    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description
        })
    return jsonify(datas)

@app.route('/internalcars')
def internalcars():

    rows = TBCarsWeb.select()

    datas = []

    for row in rows:
        datas.append({
            'id': row.id,
            'carname': row.carname,
            'carbrand': row.carbrand,
            'carmodel': row.carmodel,
            'carprice': row.carprice,
            'description': row.description
        })

    return jsonify(datas)

if __name__ == '__main__':
    create_tables()
    app.run(host='0.0.0.0', debug=True, port=5053)
