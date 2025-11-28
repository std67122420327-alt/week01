from flask import Flask

app = Flask(__name__)

@app.rout('/')
def index():
  return 'hello world!'

if __name__ == '__main__':
  app.run(debug=True)