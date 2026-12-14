import sand3d as s3d


def sliding_rod():
    rod_support = rod_support_body()
    sliding_carriage = carriage(rod_support, "sliding_carriage", x=18.05, y=0.01, z=10.01, ry=-90)
    return s3d.assembly("sliding_rod", rod_support, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carriage = s3d.at(sliding_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_carriage, frame, kind="prismatic", range=(0, 61.5))
    return sliding_carriage


def rod_support_body():
    pointed_tip_piece = s3d.transform(pointed_tip("rod_support_pointed_tip"), x=36.61, y=0.01, z=10.01)
    guide_rod_piece = s3d.transform(rod("rod_support_guide_rod", d=20.13, length=76.2), x=-7.84, y=0.01, z=10.01)
    split_collar_piece = s3d.transform(rod("rod_support_split_collar", d=2.98, length=2.54), x=41.69, y=0.01, z=10.01)
    return s3d.group("rod_support", pointed_tip_piece, guide_rod_piece, split_collar_piece)


def sliding_carriage_body(name):
    sliding_carriage_piece = s3d.transform(sliding_bushing(f"{name}_piece"), z=-12.7, ry=90)
    return s3d.group(name, sliding_carriage_piece)


def pointed_tip(name, length=12.7, diameter=11.81, tip_diameter=1.65):
    shaft_length = length * 0.6
    cone_length = length - shaft_length
    shaft = s3d.at(
        s3d.extrude("shaft", s3d.circle(diameter), shaft_length, both=True),
        ry=90,
        x=-length / 2 + shaft_length / 2,
    )
    point = s3d.at(
        s3d.cone("point", diameter, cone_length, d2=tip_diameter),
        ry=90,
        x=-length / 2 + shaft_length,
    )
    return s3d.join(shaft, point)


def rod(name, d=20.13, length=76.2):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), ry=90)


def sliding_bushing(name, length=30.48, diameter=14.22, bore_d=9.14):
    body = s3d.extrude("sleeve", s3d.circle(diameter), length, both=True)
    s3d.fillet(body, 1.78, edges="top bottom")
    bore_length = length - 2.54
    bore = s3d.extrude("bore", s3d.circle(bore_d), bore_length)
    bore = s3d.at(bore, z=-length / 2)
    body = s3d.cut(body, bore)
    return s3d.at(body, ry=90)
