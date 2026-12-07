dis = {'projector': {'qty': 5, 'status': 'active'}, 'laptop': {'qty': 10, 'status': 'inactive'},
       'printer': {'qty': 7, 'status': 'active'}, 'desktop': {'qty': 15, 'status': 'inactive'}}
print(dis.get('projector'))
print(dis.get('projector').get('qty'))
print(dis.get('laptop').get('status'))
print(dis.get('printer').get('qty'))
print(dis.get('desktop').get('status'))
