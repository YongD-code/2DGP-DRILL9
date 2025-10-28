#world[0]에는 가장 낮은 게층 layer
#world[1]에는 그 다음 게층 layer
#world[2]에는 가장 높은 게층 layer
world = [[],[],[]]

def add_object(o,depth = 0): #더하는 기능
    world[depth].append(o)

def update(): #업데이트하는 기능
    for layer in world:
        for o in layer:
            o.update()

def render(): #그리는 기능
    for layer in world:
        for o in layer:
            o.draw()

def remove_object(o): #삭제하는 기능
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    print("삭제하려는 오브젝트가 게임 월드에 없습니다.")