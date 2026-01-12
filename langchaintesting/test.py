import torch
print(torch.cuda.is_available())
print("devicename="+torch.cuda.get_device_name(0))

print(torch.__version__)  # Should show a nightly version like 2.8.0.dev+cu128
print(torch.version.cuda)  # Should show CUDA 12.8
print(torch.cuda.get_arch_list())  # Should include 'sm_120'
x = torch.rand(5, 3)
#print(x)