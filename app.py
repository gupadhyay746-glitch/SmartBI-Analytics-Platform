# app.py

from flask import (
    Flask,
    render_template

)


from analytics.dashboard_data import (
    get_kpis
)

from analytics.insights import (
    generate_insights
)


from analytics.customer_data import (
    get_customer_summary
)


from analytics.forecast_data import (
    get_forecast_data
)


from analytics.advanced_insights import (
    generate_advanced_insights
)


from flask import send_file

app = Flask(__name__)

# @app.route("/")
# def home():
#     return "SmartBI Running Successfully"



@app.route("/")
def home():

    kpis = get_kpis()
    insights = generate_insights()


    return render_template(
        "index.html",
        insights=insights,
        kpis=kpis
    )



@app.route("/customers")
def customers():

    summary = get_customer_summary()

    return render_template(
        "customers.html",
        summary=summary
    )


@app.route("/forecast")
def forecast():

    forecasts = get_forecast_data()

    return render_template(
        "forecast.html",
        forecasts=forecasts
    )


@app.route("/insights")
def insights():

    data = generate_advanced_insights()

    return render_template(
        "insights.html",
        insights=data
    )




@app.route("/download-report")
def download_report():

    return send_file(
        "reports/business_report.pdf",
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)

# if __name__ == "__main__":
#     app.run(debug=True)