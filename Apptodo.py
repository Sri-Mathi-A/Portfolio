from flask import Flask, render_template, request, redirect

app = Flask(__name__)

notes = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        note = request.form["note"]

        if note.strip():
            notes.append(note)

    return render_template("index.html", notes=notes)


@app.route("/delete/<int:index>")
def delete(index):

    notes.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
