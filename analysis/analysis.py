import h5py
import numpy as np
import matplotlib.pyplot as plt
import glob 

filename = 'data\\1F_D4_video2026-10-08T07_43_02.avi.261126_141752.h5'

with h5py.File(filename, 'r') as f:
    dset_names = list(f.keys())
    tracking = f['tracks'][:]



fig, ax = plt.subplots()
ax.plot(tracking[0, 0, 0, :,], tracking[0, 1, 0, :])
plt.show()

#(track, xy, nodes, frames)
print(tracking.shape)


#average the 5 x and y nodes across every frame
#values in first frame of xy coordinates of all nodes
print(tracking[0,:,:,0])

print('---------')
avg_nodes= np.mean(tracking[0,:,:,:], axis=1, keepdims=True)
#checking against the first frame of xy coordinates of all nodes
print(avg_nodes[:,:,0])
print(avg_nodes.shape) #(xy, node, frames)

#trajectory plot
x=avg_nodes[0, 0, :]
y=avg_nodes[1, 0, :]
print(x.shape)

time_matrix=np.arange(len(avg_nodes[0, 0, :]))
print(time_matrix.shape)

fig, ax=plt.subplots()
plt.scatter(x, y, c=time_matrix, cmap='plasma', marker='o', s=1) #plot according to matplotlib documentation
plt.xlabel("x positions")
plt.ylabel("y positions")
plt.colorbar(label='time')
plt.show()

fig, ax=plt.subplots()
plt.scatter(avg_nodes[0,0,:], y, c=time_matrix, cmap='plasma', marker='o', s=1) #plot according to matplotlib documentation
plt.xlabel("time")
plt.ylabel("y positions")
plt.show()

#time dwelled in these binned parts of the track
fig, ax=plt.subplots()
ax.hist(y, bins=10, linewidth=0.5, edgecolor='black')
plt.show()

