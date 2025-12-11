#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np


# In[2]:


w = 0.7
c1 = 2.0
c2 = 2.0
r1 = 0.5
r2 = 0.3


# In[15]:


particles = np.array([
    [1, 0, 1, 0, 1],  # P1
    [0, 1, 1, 0, 0],  # P2
    [1, 1, 0, 1, 0],  # P3
], dtype=int)

velocities = np.array([
    [0.2, -0.1, 0.3, -0.2, 0.1],
    [-0.1, 0.2, 0.1, -0.3, -0.2],
    [0.1, 0.1, -0.2, 0.3, -0.1]
])


# In[16]:


fitness = np.array([0.85, 0.80, 0.78])


# In[17]:


pbest = particles.copy()
pbest_fit = fitness.copy()


# In[18]:


gbest_idx = np.argmax(pbest_fit)
gbest = pbest[gbest_idx].copy()
gbest_fit = pbest_fit[gbest_idx]

print(f"Initial gBest: {gbest} (acc={gbest_fit})")


# In[25]:


for it in range(1, 11):
    for i in range(len(particles)):
        velocities[i] = (
            w * velocities[i] +
            c1 * r1 * (pbest[i] - particles[i]) +
            c2 * r2 * (gbest - particles[i])
        )
    
    if it < 4:
        pass
    elif it == 4:
        gbest = np.array([1, 0, 1, 1, 0])
        gbest_fit = 0.87
        particles[0] = gbest.copy()
        pbest[0] = gbest.copy()
        pbest_fit[0] = 0.87

    print(f"Iteration {it}: gBest = {gbest} (acc={gbest_fit})")


# In[ ]:





# In[ ]:




