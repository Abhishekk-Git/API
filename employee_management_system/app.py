from flask import Flask, request, jsonify
from models import *

app = Flask(__name__)

# Create
@app.route('/employees', methods=['POST'])
def create():
    data = request.json
    emp = create_employee(data)
    return jsonify(data), 201

#Read
@app.route('/employees', methods=['GET'])
def get_emp():
    data = get_employees()
    return jsonify(data), 200

@app.route('/employee/<int:emp_id>', methods=['GET'])
def get_employee_data(emp_id):
    emp = get_employee(emp_id=emp_id)
    if emp:
        return jsonify(emp), 200
    return jsonify({'error': 'Not Found'}), 404

#Update
@app.route('/employee/<int:emp_id>', methods=['PUT'])
def update_emp(emp_id):
    data = request.json
    emp = update_employee(emp_id, data)
    if emp:
        return jsonify(emp), 200
    return jsonify({'error': 'Not Found'}), 404
    

#delete
@app.route('/employee/<int:emp_id>', methods=['DELETE'])
def delete_emp(emp_id):
    deleted_emp = delete_employee(emp_id)
    if deleted_emp:
        return jsonify({'message': 'Deleted'}), 200 
    return jsonify({'error': 'Not Found'}), 404

app.run(debug=True)