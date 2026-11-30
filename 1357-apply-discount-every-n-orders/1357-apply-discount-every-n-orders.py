class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        
        self.a = 0;self.n = n;self.dis = discount
        
        self.abhi = dict(zip(products, prices))# this operation will make a dictionary with key as product[i](ith product id) and its value corresponding price
         
    def getBill(self, product: List[int], amount: List[int]) -> float:
        
        self.a+=1;self.total = 0
        
        for i in range(len(product)):self.total += self.abhi[product[i]]*amount[i]# calculating the total amount
            
        
        if self.a%self.n==0:return self.total - (self.dis * self.total)/100# applying the discount 
        else:return self.total
            
            
            
            
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)