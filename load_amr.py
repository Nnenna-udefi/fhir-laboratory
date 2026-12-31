import csv, json, urllib.request

BASE = "http://localhost:8080/fhir"
ABX = {"Ciprofloxacin": "18906-8", "Ceftriaxone": "18895-3",
       "Gentamicin": "18928-2", "Cloxacillin": "18910-0"}

def put(kind, id, body):
    data = json.dumps({"resourceType": kind, "id": id, **body}).encode()
    req = urllib.request.Request(f"{BASE}/{kind}/{id}", data, method="PUT",
                                 headers={"Content-Type": "application/fhir+json"})
    urllib.request.urlopen(req)

for r in csv.DictReader(open("amr_small.csv")):
    who = {"reference": f"Patient/{r['patient']}"}
    put("Patient", r["patient"], {"gender": r["gender"], "birthDate": r["birth_year"]})
    put("Specimen", r["isolate"], {"subject": who, "type": {"text": r["specimen"]}})
    put("Observation", f"{r['isolate']}-{ABX[r['antibiotic']]}", {
        "status": "final",
        "code": {"coding": [{"system": "http://loinc.org", "code": ABX[r["antibiotic"]]}],
                 "text": r["antibiotic"]},
        "subject": who,
        "specimen": {"reference": f"Specimen/{r['isolate']}"},
        "valueString": r["organism"],
        "interpretation": [{"coding": [{
            "system": "http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation",
            "code": r["result"]}]}]})
    print("loaded", r["isolate"], r["antibiotic"])