select *
from online_retail
limit 10;



SELECT DATE(InvoiceDate) AS SaleDate, SUM(Quantity) AS ItemsSold
FROM online_retail
GROUP BY DATE(InvoiceDate)
ORDER BY SaleDate;


SELECT
  SaleDate,
  ItemsSold,
  SUM(ItemsSold) OVER (ORDER BY SaleDate) AS RunningTotal
FROM (
  SELECT DATE(InvoiceDate) AS SaleDate, SUM(Quantity) AS ItemsSold
  FROM online_retail
  GROUP BY DATE(InvoiceDate)
  ORDER BY SaleDate
) daily_sales;


SELECT
  DATE(InvoiceDate) AS SaleDate,
  SUM(Quantity * UnitPrice) AS TotalSales
FROM online_retail
GROUP BY DATE(InvoiceDate)
ORDER BY SaleDate;


SELECT
  SaleDate,
  TotalSales,
  SUM(TotalSales) OVER (ORDER BY SaleDate) AS RunningTotalSales
FROM (
  SELECT DATE(InvoiceDate) AS SaleDate, SUM(Quantity * UnitPrice) AS TotalSales
  FROM online_retail
  GROUP BY DATE(InvoiceDate)
  ORDER BY SaleDate
) daily_sales;