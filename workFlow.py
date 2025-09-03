## Assign variables

fc = "Highways"
fields = arcpy.ListFields(fc)
fieldName = "HWY_SYMBOL"

 ## Use a for-loop and the Calculate Field tool to update values in the HWY_SYMBOL field.

## in Python prompt NOT notebook
arcpy.management.CalculateField('Highways', 'HWY_SYMBOL', "'Highway', + !HWY_SYMBOL!")

## nOw BaCK TO THE nOTeBOoK!

for field in fields:
    if field.name == fieldName:
        arcpy.management.CalculateField(fc, fieldName,"'Highway', + !HWY_SYMBOL!")
    else:
        pass
