REQUIRED=["product","country","launch_date","owner"]
def validate(record):
    missing=[f for f in REQUIRED if not record.get(f)]
    return {"valid":not missing,"missing":missing}
