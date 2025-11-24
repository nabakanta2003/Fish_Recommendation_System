from flask import Flask, render_template, request, jsonify, url_for
import pickle
import os


app = Flask(__name__)


file_path = os.path.join(os.path.dirname(__file__), 'prediction.pkl')
with open(file_path, 'rb') as file:
  prediction_model = pickle.load(file)



@app.route('/', methods=['GET', 'POST'])
def interactive_form():
    if request.method == 'POST':

        input_ph = float(request.form['ph'])
        input_temparature = float(request.form['temparature'])
        input_turbidity = float(request.form['turbidity'])

        
        
        fish_dataset = ['Carpio', 'Katla', 'Koi', 'Magur', 'Pangas', 'Prawn', 'Rui', 'Shrimp', 'SilverCup', 'Sing', 'Tilapia']

        predicted_fish_index = prediction_model.predict([[input_ph, input_temparature, input_turbidity]])
    
        
        return jsonify({
            'message': fish_dataset[predicted_fish_index[0]]
        })
    else:
        print("I am on the way...")

    return render_template('index.html')

    
if __name__ == '__main__':
    app.run(debug=True)

