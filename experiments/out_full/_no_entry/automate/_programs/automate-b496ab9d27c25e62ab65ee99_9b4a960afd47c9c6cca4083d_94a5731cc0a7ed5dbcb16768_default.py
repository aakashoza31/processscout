import sand3d as s3d


def linear_slide():
    guide_base = guide_base_body()
    sliding_carriage = carriage(guide_base, "sliding_carriage", x=-0.03, y=-12.98, z=96.42, ry=90)
    return s3d.assembly("linear_slide", guide_base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_bar = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_bar, frame, kind="prismatic", range=(-9, 5.7))
    return sliding_bar


def guide_base_body():
    slide_guide_piece = s3d.transform(slide_guide("guide_base_piece"), x=-0.03, y=24.73, z=48.19, rx=90, ry=0, rz=0)
    return s3d.group("guide_base", slide_guide_piece)


def sliding_carriage_body(name):
    sliding_carriage_piece = s3d.transform(sliding_bar(f"{name}_piece"), x=30.35, y=-24.77, z=1.67, rx=0, ry=90, rz=0)
    return s3d.group(name, sliding_carriage_piece)


def slide_guide(name, length=203.2, width=96.44, height=75.44, bore=50.8, pitch=71.04):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    channel = s3d.extrude("channel", s3d.rect(length - 2 * bore / 2, width - 2 * bore / 2), height, both=True)
    body = s3d.cut(body, channel)
    s3d.hole(body, bore, depth=width, on=s3d.grid(1, 2, 0, pitch).turn(rx=90))
    return body


def sliding_bar(name):
    return s3d.extrude(name, s3d.rect(188.47, 49.53), 60.71, both=True)
