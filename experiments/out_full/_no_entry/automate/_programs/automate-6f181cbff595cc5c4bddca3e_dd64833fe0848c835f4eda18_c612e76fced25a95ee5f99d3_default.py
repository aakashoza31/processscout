import sand3d as s3d


def threaded_rotary_sleeve():
    fixed_housing = fixed_housing_body()
    rotating_spindle = spindle(fixed_housing, "rotating_spindle", x=0.02, y=-0.04, z=25.35)
    return s3d.assembly("threaded_rotary_sleeve", fixed_housing, rotating_spindle, rotating_spindle=rotating_spindle)


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_spindle = s3d.at(rotating_spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_spindle, frame, kind="continuous")
    return rotating_spindle


def fixed_housing_body():
    threaded_sleeve_piece = threaded_sleeve("threaded_sleeve_piece")
    threaded_sleeve_piece = s3d.transform(threaded_sleeve_piece, x=0.02, y=-0.04, z=25.35)
    return s3d.group("fixed_housing", threaded_sleeve_piece)


def rotating_spindle_body(name):
    central_shaft_piece = central_shaft(f"{name}_piece")
    central_shaft_piece = s3d.transform(central_shaft_piece, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, central_shaft_piece)


def threaded_sleeve(name, d=41.91, length=50.8, bore_d=24.13, core_d=28.1, fin_t=0.79, pitch=3.97, fin_count=11):
    sleeve = s3d.extrude(name, s3d.circle(core_d), length, both=True)
    sleeve = s3d.hole(sleeve, bore_d)
    sleeve = cooling_fins(sleeve, d, bore_d, fin_t, pitch, length, fin_count)
    return sleeve


def cooling_fins(sleeve, diameter, bore, thickness, pitch, length, count):
    fin = s3d.extrude("fin", s3d.circle(diameter), thickness, both=True)
    fin = s3d.hole(fin, bore)
    middle = length / 2 - thickness / 2 - (count - 1) * pitch / 2
    frames = s3d.grid(1, count, 0, pitch, on=s3d.Frame((0, 0, middle), normal=(0, 1, 0))).turn(rx=90)
    sleeve = s3d.join(sleeve, s3d.at(fin, on=frames))
    foot = s3d.at(s3d.extrude("foot", s3d.circle(diameter), thickness, both=True), z=-length / 2 + thickness / 2)
    foot = s3d.hole(foot, bore)
    return s3d.join(sleeve, foot)


def central_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(21.59), 50.8, both=True))
