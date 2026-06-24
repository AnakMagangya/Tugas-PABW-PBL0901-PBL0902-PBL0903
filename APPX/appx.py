from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

@app.route('/')
def masukkeindeks():
    alamatserver_ms1_dba = "http://localhost:5051/cars"
    datas_dba = requests.get(alamatserver_ms1_dba)
    rows_dba = json.loads(datas_dba.text)

    alamatserver_ms3_dbb = "http://localhost:5053/cars"
    datas_dbb = requests.get(alamatserver_ms3_dbb)
    rows_dbb = json.loads(datas_dbb.text)

    return render_template('index.html', rows_dba=rows_dba, rows_dbb=rows_dbb)

@app.route('/ms1')
def ms1():
    servermana = 'MS1'
    alamatserver = "http://localhost:5051/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows, servermana=servermana, DB='DB-A')

@app.route('/ms2')
def ms2():
    servermana = 'MS2'
    alamatserver = "http://localhost:5052/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('indexms.html', rows=rows, servermana=servermana, DB='DB-A')

@app.route('/ms3')
def ms3():

    datas_dbb = requests.get(
        "http://localhost:5053/internalcars"
    )
    rows_dbb = datas_dbb.json()

    datas_dba = requests.get(
        "http://localhost:5052/internalcars"
    )
    rows_dba = datas_dba.json()

    return render_template(
        'indexms3.html',
        rows_dba=rows_dba,
        rows_dbb=rows_dbb,
        servermana='MS3'
    )

# ---------------- CREATE ----------------
@app.route('/createcar/<ms>')
def createcar(ms):
    return render_template('createcar.html', servermana=ms)

@app.route('/createcarsave_ms1', methods=['POST'])
def createcarsave_ms1():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS1"

    datacar = {
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    datacar_json = json.dumps(datacar)
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}
    requests.post("http://localhost:5051/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('ms1'))

@app.route('/createcarsave_ms2', methods=['POST'])
def createcarsave_ms2():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS2"

    datacar = {
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    datacar_json = json.dumps(datacar)
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}
    requests.post("http://localhost:5052/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('ms2'))

@app.route('/createcarsave_ms3', methods=['POST'])
def createcarsave_ms3():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = "input from appx to MS3"

    datacar = {
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    datacar_json = json.dumps(datacar)
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}
    requests.post("http://localhost:5053/cars/", data=datacar_json, headers=headers)
    return redirect(url_for('ms3'))

# ---------------- READ ----------------
@app.route('/readcar/<ms>')
def readcar(ms):
    if ms in ['MS1', 'MS2']:
        alamatserver = "http://localhost:5051/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-A')
    elif ms == 'MS3':
        alamatserver = "http://localhost:5053/cars"
        datas = requests.get(alamatserver)
        rows = json.loads(datas.text)
        return render_template('readcar.html', rows=rows, servermana=ms, DB='DB-B')

# ---------------- UPDATE ----------------
@app.route('/updatecar/<ms>')
def updatecar(ms):
    return render_template('updatecar.html', servermana=ms)

@app.route('/updatecarsave/<ms>', methods=['POST'])
def updatecarsave(ms):
    car_id = request.form['carId']
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    fdesc = f"update from appx to {ms}"

    datacar = {
        "id": car_id,
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice,
        "description": fdesc
    }
    datacar_json = json.dumps(datacar)
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    if ms == 'MS1':
        alamatserver = "http://localhost:5051/updatecarsave/MS1"
        redirect_target = 'ms1'
    elif ms == 'MS2':
        alamatserver = "http://localhost:5052/updatecarsave/MS2"
        redirect_target = 'ms2'
    elif ms == 'MS3':
        alamatserver = "http://localhost:5053/updatecarsave/MS3"
        redirect_target = 'ms3'
    else:
        return "Invalid microservice", 400

    requests.post(alamatserver, data=datacar_json, headers=headers)
    return redirect(url_for(redirect_target))

# ---------------- DELETE ----------------
@app.route('/deletecar/<ms>')
def deletecar(ms):
    return render_template('deletecar.html', servermana=ms)

@app.route('/deletecarsave/<ms>', methods=['POST'])
def deletecarsave(ms):
    car_id = request.form['carId']
    datacar = {"id": car_id}
    datacar_json = json.dumps(datacar)
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    if ms == 'MS1':
        alamatserver = "http://localhost:5051/deletecarsave/MS1"
        redirect_target = 'ms1'
    elif ms == 'MS2':
        alamatserver = "http://localhost:5052/deletecarsave/MS2"
        redirect_target = 'ms2'
    elif ms == 'MS3':
        alamatserver = "http://localhost:5053/deletecarsave/MS3"
        redirect_target = 'ms3'
    else:
        return "Invalid microservice", 400

    requests.post(alamatserver, data=datacar_json, headers=headers)
    return redirect(url_for(redirect_target))

# ---------------- SEARCH ----------------
@app.route('/searchcar/<ms>')
def searchcar(ms):
    return render_template('searchcar.html', servermana=ms)

@app.route('/searchcarsave/<ms>', methods=['GET'])
def searchcarsave(ms):
    keyword = request.args.get('keyword')
    headers = {'Content-Type': 'application/json', 'Accept': 'text/plain'}

    if ms == 'MS1':
        alamatserver = f"http://localhost:5051/searchcar?keyword={keyword}"
    elif ms == 'MS2':
        alamatserver = f"http://localhost:5052/searchcar?keyword={keyword}"
    elif ms == 'MS3':
        alamatserver = f"http://localhost:5053/searchcar?keyword={keyword}"
    else:
        return "Invalid microservice", 400

    datas = requests.get(alamatserver, headers=headers)
    rows = json.loads(datas.text)
    return render_template('searchcar.html', rows=rows, servermana=ms, keyword=keyword)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
