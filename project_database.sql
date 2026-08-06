SELECT c.login,
    COUNT(o."courierId") AS orders_in_delivery
FROM "Couriers" c
    LEFT JOIN "Orders" o ON c.id = o."courierId" 
        AND o."inDelivery" = TRUE
GROUP BY c.login
ORDER BY orders_in_delivery DESC;


SELECT track,
    CASE 
        WHEN "finished" = TRUE THEN 2
        WHEN "cancelled" = TRUE THEN -1
        WHEN "inDelivery" = TRUE THEN 1
        ELSE 0
    END AS status
FROM "Orders";