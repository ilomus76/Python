if __name__ == '__main__':
    # by using if __name__ == '__main__', all of command should be typed with more 4 spaces in front of each line.
    class ImageSensor:
        def __init__(self,sensor_name,x_chip_size,y_chip_size, pixel_size,cra,split_pixel,hdr,bit_depth,exp_num,file_name):
           self.sensor_name = self.sensor_name
           self.x_chip_size = x_chip_size * 10
           self.y_chip_size = y_chip_size * 10 
           self.pixel_size = pixel_size
           self.cra = cra
           self.split_pixel=split_pixel # split Vs single exposure 
           self.hdr =hdr    
           self.bit_depth = 12
           self.exp_num = exp_num
           self.file_name = file_name
        def raw_image_data_read(self,file_name,bit_depth):
            self.file_name=file_name
            self.bit_depth = bit_depth
        def sensor_name(self):
            print(f"{self.sensor_name}의 power up 이 제대로 동작되었습니다.")
            
            
    
    AR0233 = ImageSensor(AR0233,8,9,3.0,30,False,True,12,1,"")
   
else:
    pass