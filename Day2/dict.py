devices={}
print(f'No. of devices: {len(devices)}')
c=0
while(c<5):
    K=input('Enter a device id:')
    if K in devices:
        print(f'Sorry the device id {K} is already exists')
        continue

    else:
        dname=input('Enter a device name:')
        devices[K]=dname

        c=c+1
        print(f'\nNo. of devices: {len(devices)}')
        print('List of devices:-')
        for key in devices:
            print(f'{key}: {devices[key]}')