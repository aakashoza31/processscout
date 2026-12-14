import sand3d as s3d

THICKNESS = 18
OFFSET = 25

# Measured outline, shifted by half-width and half-height so its footprint is centred.
OUTLINE = [
    (-166.02, -250), (-196.02, -250), (-158.94, 173.86), (-156.88, 197.40),
    s3d.arc(through=(-160.16, 213.87), to=(-171.77, 226.00)), (-193.52, 238.56),
    s3d.arc(through=(-195.35, 240.39), to=(-196.02, 242.89)), (-196.02, 250),
] + [
    (53.98, 250), (53.98, 242.64),
    s3d.arc(through=(53.18, 239.93), to=(51.04, 238.08)), (13.45, 224.40),
    s3d.arc(through=(-45.36, 185.30), to=(-79.77, 123.62)), (-122.91, -63.25),
    s3d.arc(through=(-117.16, -88.68), to=(-93.68, -100)), (182.90, -100),
] + [
    (196.02, -100), (196.02, -250), (166.02, -250), (146.51, -165.50),
    s3d.arc(through=(139.48, -154.35), to=(127.03, -150)), (-127.03, -150),
    s3d.arc(through=(-139.48, -154.35), to=(-146.51, -165.50)), (-166.02, -250),
]
part = s3d.extrude("ExtrudedProfile", s3d.poly(OUTLINE), THICKNESS)
