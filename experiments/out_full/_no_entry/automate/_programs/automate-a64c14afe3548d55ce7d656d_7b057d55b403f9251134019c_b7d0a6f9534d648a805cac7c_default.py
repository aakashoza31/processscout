import sand3d as s3d


def adjustable_mounting_plate():
    fixed_plate = fixed_plate_body()
    sliding_plate = plate(fixed_plate, "sliding_plate", x=19.06, y=-40.76, z=57.14, ry=-90, rz=-90)
    return s3d.assembly("adjustable_mounting_plate", fixed_plate, sliding_plate)


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_plate = s3d.at(sliding_plate_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_plate, frame, kind="prismatic", range=(0, 76.7))
    return sliding_plate


def fixed_plate_body():
    mounting_plate_2 = s3d.transform(mounting_plate("mounting_plate_2"), x=0.01, y=38.35, z=38.09)
    return s3d.group("fixed_plate", mounting_plate_2)


def sliding_plate_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), x=-19.05, y=-19.05, z=2.38, rx=90)
    return s3d.group(name, piece)


def mounting_plate(name, width=76.2, thickness=4.76, bore_d=12.7, pitch=38.1):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), thickness, both=True), rx=90)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 2, pitch, pitch, on=plate.face("+Y")))
    return plate
