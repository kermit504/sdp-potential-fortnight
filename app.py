from flask import Flask 
import os 
import random 
app = Flask(__name__)  #creates a flask application 
@app.route('/') #defines homepage?
def home(): #display hello from sdp
    return 'Hello from SDP!' 
if __name__ == '__main__': 
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000))) #start server on pot 5k 