## CustomerOrders

OrderID | CustomerEmail | SerialNumber | OrderDate | Status | TotalSalePrice | TotalCost | Profit
--- | --- | --- | --- | --- | --- | --- | ---
1 | customer@email.com | SN0001 | 2023-01-01 | Status | 150.0 | 100.0 | 50.0

## sqlite_sequence

name | seq
--- | ---
Users | 23
CustomerOrders | 1
Refurbishments | 1
Costs | 1
PartOrders | 1
Sales | 1

## Refurbishments

RefurbishmentID | SerialNumber | StartDate | EndDate | Steps | RefurbishmentCost
--- | --- | --- | --- | --- | ---
1 | SN0001 | 2023-01-01 | 2023-01-10 | Refurbishment steps | 50.0

## Costs

CostID | SerialNumber | Type | Amount | Date
--- | --- | --- | --- | ---
1 | SN0001 | Type | 100.0 | 2023-01-01

## PartOrders

PartOrderID | PartDescription | PurchaseDate | Quantity | CostPerItem | TotalCost
--- | --- | --- | --- | --- | ---
1 | Part Description | 2023-01-01 | 5 | 20.0 | 100.0

## Customers

Email | Name | ContactInfo | Address
--- | --- | --- | ---
customer@email.com | Customer Name | Contact Info | Address

## Users

UserID | Username | Password | Role | Email
--- | --- | --- | --- | ---
18 | user | 123 | Admin | Lewisb666@protonmail.com

## Sales

SaleID | CustomerName | CustomerEmail | SerialNumber | SaleDate | TrackingNumber | Notes
--- | --- | --- | --- | --- | --- | ---
1 | Customer Name | customer@email.com | 12345 | 2023-01-01 | TN0001 | Notes

## ItemTypes

TypeID | TypeName
--- | ---
1 | Consoles
2 | Games
3 | iPods
4 | Phones
5 | PCs
6 | PC Accessories
7 | Other

## Inventory

SerialNumber | Description | Type | Condition | PurchasePrice | SalePrice | Quantity | PurchaseDate | Notes
--- | --- | --- | --- | --- | --- | --- | --- | ---
1234 | nw2 | Games | new | 1.0 |  | 1 | 1111 | dhod
123jy | mnjgiuy | Games | kyho | 1.5 | 1.0 | 1 | 12/4/23 | 
13234567 | CallOfDuty Xbox 360 | Games | new | 12.0 |  | 1 | 12/4/23 | tewst

