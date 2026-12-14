import sand3d as s3d


def pivoting_lever():
    fixed_lever = fixed_lever_body()
    spinning_pin = pin(fixed_lever, "spinning_pin", x=10.69, y=0.03, z=2.72, rx=90)
    return s3d.assembly("pivoting_lever", fixed_lever, spinning_pin)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spinning_pin = s3d.at(spinning_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spinning_pin, frame, kind="continuous")
    return spinning_pin


def fixed_lever_body():
    lever_bar = lever_bar_part("fixed_lever_lever_bar")
    lever_bar = s3d.transform(lever_bar, x=-0.03, y=1.03, z=2.72, rx=0, ry=0, rz=0)
    return s3d.group("fixed_lever", lever_bar)


def spinning_pin_body(name):
    piece = pivot_pin(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def lever_bar_part(name, length=31.17, thickness=2, height=5.44, bore_d=2.13, bore_x=10.72):
    bar = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    s3d.hole(bar, bore_d, on=s3d.local(bar, bore_x, 0, 0, rx=90))
    return bar


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.13), 20.0, both=True), rx=90)
