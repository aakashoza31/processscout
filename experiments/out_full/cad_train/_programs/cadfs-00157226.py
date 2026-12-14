import sand3d as s3d

OUTER_D = 7.9
LENGTH = 38.5
BORE_D = 3.2
GROOVE_D = 7.1
END_BAND = 3.0
GROOVE_W = 0.7

R = OUTER_D / 2
RI = BORE_D / 2
RG = GROOVE_D / 2
profile = [
    (RI, 0), (R, 0),
    (R, END_BAND - GROOVE_W), (RG, END_BAND - GROOVE_W),
    (RG, END_BAND), (R, END_BAND),
    (R, LENGTH - END_BAND), (RG, LENGTH - END_BAND),
    (RG, LENGTH - END_BAND + GROOVE_W), (R, LENGTH - END_BAND + GROOVE_W),
    (R, LENGTH), (RI, LENGTH)
]
body = s3d.revolve("sleeve", profile)
body = s3d.at(body, rx=90, z=R)
