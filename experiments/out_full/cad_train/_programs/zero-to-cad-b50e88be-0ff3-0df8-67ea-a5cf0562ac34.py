import sand3d as s3d
OUTER_DIA = 60.0
INNER_DIA = 30.0
THICKNESS = 8.0
FILLET_RADIUS = 3.0
profile = [(27.0, 0.0), s3d.arc(center=(27.0, 3.0), r=3.0, start=-90.0, end=0.0), (30.0, 5.0), s3d.arc(center=(27.0, 5.0), r=3.0, start=0.0, end=90.0), (18.0, 8.0), s3d.arc(center=(18.0, 5.0), r=3.0, start=90.0, end=180.0), (15.0, 3.0), s3d.arc(center=(18.0, 3.0), r=3.0, start=180.0, end=270.0), (27.0, 0.0)]
washer = s3d.revolve("FilletedWasher", profile)