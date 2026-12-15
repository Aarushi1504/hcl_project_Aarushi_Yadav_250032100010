-- ============================================================================
-- ShopSphere Product Return and Refund Analysis
-- Oracle SQL Star Schema DDL (Oracle 19c / 21c / XE Compatible)
-- ============================================================================

-- Drop existing tables in reverse dependency order (safe re-run)
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE FACT_PRODUCT_RETURN CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_ORDER CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_CUSTOMER CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_PRODUCT CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_RETURN_REASON CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_DATE CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DIM_REGION CASCADE CONSTRAINTS';
EXCEPTION WHEN OTHERS THEN IF SQLCODE != -942 THEN RAISE; END IF;
END;
/

-- 1. DIM_REGION
CREATE TABLE DIM_REGION (
    Region_ID      VARCHAR2(10)  NOT NULL,
    Region         VARCHAR2(20)  NOT NULL,
    State          VARCHAR2(40)  NOT NULL,
    City_Tier      VARCHAR2(15)  NOT NULL,
    Logistics_Hub  VARCHAR2(20)  NOT NULL,
    CONSTRAINT PK_DIM_REGION PRIMARY KEY (Region_ID),
    CONSTRAINT CHK_REG_ZONE CHECK (Region IN ('North', 'South', 'East', 'West')),
    CONSTRAINT CHK_REG_TIER CHECK (City_Tier IN ('Metro', 'Tier-1', 'Tier-2', 'Tier-3'))
);

-- 2. DIM_DATE
CREATE TABLE DIM_DATE (
    Date_Key         NUMBER(8)     NOT NULL,
    Full_Date        DATE          NOT NULL,
    Year             NUMBER(4)     NOT NULL,
    Quarter          VARCHAR2(5)   NOT NULL,
    Month_Number     NUMBER(2)     NOT NULL,
    Month_Name       VARCHAR2(10)  NOT NULL,
    Year_Month       VARCHAR2(7)   NOT NULL,
    Day_Of_Week      VARCHAR2(15)  NOT NULL,
    Is_Weekend       VARCHAR2(5)   NOT NULL,
    Festival_Season  VARCHAR2(30)  NOT NULL,
    CONSTRAINT PK_DIM_DATE PRIMARY KEY (Date_Key),
    CONSTRAINT UQ_DIM_DATE_FULL UNIQUE (Full_Date),
    CONSTRAINT CHK_DATE_MONTH CHECK (Month_Number BETWEEN 1 AND 12),
    CONSTRAINT CHK_DATE_WKND CHECK (Is_Weekend IN ('Yes', 'No'))
);

-- 3. DIM_RETURN_REASON
CREATE TABLE DIM_RETURN_REASON (
    Reason_ID        VARCHAR2(10)  NOT NULL,
    Return_Reason    VARCHAR2(60)  NOT NULL,
    Reason_Category  VARCHAR2(30)  NOT NULL,
    Is_Controllable  VARCHAR2(5)   NOT NULL,
    CONSTRAINT PK_DIM_RETURN_REASON PRIMARY KEY (Reason_ID),
    CONSTRAINT CHK_RSN_CTRL CHECK (Is_Controllable IN ('Yes', 'No'))
);

-- 4. DIM_PRODUCT
CREATE TABLE DIM_PRODUCT (
    Product_ID           VARCHAR2(20)   NOT NULL,
    Product_Name         VARCHAR2(100)  NOT NULL,
    Product_Category     VARCHAR2(50)   NOT NULL,
    Product_Subcategory  VARCHAR2(60)   NOT NULL,
    Product_Price        NUMBER(10, 2)  NOT NULL,
    Supplier             VARCHAR2(60)   NOT NULL,
    Warranty_Months      NUMBER(3)      NOT NULL,
    Is_Fragile           VARCHAR2(5)    NOT NULL,
    CONSTRAINT PK_DIM_PRODUCT PRIMARY KEY (Product_ID),
    CONSTRAINT CHK_PROD_PRICE CHECK (Product_Price > 0),
    CONSTRAINT CHK_PROD_FRAG CHECK (Is_Fragile IN ('Yes', 'No'))
);

-- 5. DIM_CUSTOMER
CREATE TABLE DIM_CUSTOMER (
    Customer_ID            VARCHAR2(20)  NOT NULL,
    Customer_Segment       VARCHAR2(20)  NOT NULL,
    Region_ID              VARCHAR2(10)  NOT NULL,
    Region                 VARCHAR2(20)  NOT NULL,
    Account_Tenure_Months  NUMBER(4)     NOT NULL,
    Preferred_Channel      VARCHAR2(30)  NOT NULL,
    CONSTRAINT PK_DIM_CUSTOMER PRIMARY KEY (Customer_ID),
    CONSTRAINT FK_CUST_REGION FOREIGN KEY (Region_ID) REFERENCES DIM_REGION (Region_ID),
    CONSTRAINT CHK_CUST_SEG CHECK (Customer_Segment IN ('Regular', 'Premium', 'New', 'VIP'))
);

-- 6. DIM_ORDER
CREATE TABLE DIM_ORDER (
    Order_ID            VARCHAR2(20)   NOT NULL,
    Customer_ID         VARCHAR2(20)   NOT NULL,
    Region_ID           VARCHAR2(10)   NOT NULL,
    Region              VARCHAR2(20)   NOT NULL,
    Primary_Product_ID  VARCHAR2(20)   NOT NULL,
    Purchase_Date       DATE           NOT NULL,
    Date_Key            NUMBER(8)      NOT NULL,
    Sales_Channel       VARCHAR2(30)   NOT NULL,
    Payment_Method      VARCHAR2(30)   NOT NULL,
    Total_Units         NUMBER(5)      NOT NULL,
    Order_Value         NUMBER(12, 2)  NOT NULL,
    CONSTRAINT PK_DIM_ORDER PRIMARY KEY (Order_ID),
    CONSTRAINT FK_ORD_CUST FOREIGN KEY (Customer_ID) REFERENCES DIM_CUSTOMER (Customer_ID),
    CONSTRAINT FK_ORD_REG FOREIGN KEY (Region_ID) REFERENCES DIM_REGION (Region_ID),
    CONSTRAINT FK_ORD_PROD FOREIGN KEY (Primary_Product_ID) REFERENCES DIM_PRODUCT (Product_ID),
    CONSTRAINT FK_ORD_DATE FOREIGN KEY (Date_Key) REFERENCES DIM_DATE (Date_Key),
    CONSTRAINT CHK_ORD_UNITS CHECK (Total_Units >= 1),
    CONSTRAINT CHK_ORD_VAL CHECK (Order_Value > 0),
    CONSTRAINT CHK_ORD_CHAN CHECK (Sales_Channel IN ('Mobile App', 'Web Portal', 'Marketplace Partner'))
);

-- 7. FACT_PRODUCT_RETURN
CREATE TABLE FACT_PRODUCT_RETURN (
    Return_ID            VARCHAR2(20)   NOT NULL,
    Order_ID             VARCHAR2(20)   NOT NULL,
    Product_ID           VARCHAR2(20)   NOT NULL,
    Customer_ID          VARCHAR2(20)   NOT NULL,
    Region_ID            VARCHAR2(10)   NOT NULL,
    Reason_ID            VARCHAR2(10)   NOT NULL,
    Return_Date          DATE           NOT NULL,
    Purchase_Date        DATE           NOT NULL,
    Product_Category     VARCHAR2(50)   NOT NULL,
    Product_Subcategory  VARCHAR2(60)   NOT NULL,
    Product_Price        NUMBER(10, 2)  NOT NULL,
    Quantity             NUMBER(5)      NOT NULL,
    Return_Reason        VARCHAR2(60)   NOT NULL,
    Return_Status        VARCHAR2(20)   NOT NULL,
    Refund_Status        VARCHAR2(20)   NOT NULL,
    Refund_Amount        NUMBER(12, 2)  NOT NULL,
    Order_Value          NUMBER(12, 2)  NOT NULL,
    Sales_Channel        VARCHAR2(30)   NOT NULL,
    Region               VARCHAR2(20)   NOT NULL,
    Customer_Segment     VARCHAR2(20)   NOT NULL,
    Product_Condition    VARCHAR2(30)   NOT NULL,
    Supplier             VARCHAR2(60)   NOT NULL,
    Days_To_Return       NUMBER(5)      NOT NULL,
    Days_To_Refund       NUMBER(5)      NULL,
    Is_Expedited_Refund  VARCHAR2(5)    NOT NULL,
    CONSTRAINT PK_FACT_RETURN PRIMARY KEY (Return_ID),
    CONSTRAINT FK_RET_ORDER FOREIGN KEY (Order_ID) REFERENCES DIM_ORDER (Order_ID),
    CONSTRAINT FK_RET_PROD FOREIGN KEY (Product_ID) REFERENCES DIM_PRODUCT (Product_ID),
    CONSTRAINT FK_RET_CUST FOREIGN KEY (Customer_ID) REFERENCES DIM_CUSTOMER (Customer_ID),
    CONSTRAINT FK_RET_REG FOREIGN KEY (Region_ID) REFERENCES DIM_REGION (Region_ID),
    CONSTRAINT FK_RET_RSN FOREIGN KEY (Reason_ID) REFERENCES DIM_RETURN_REASON (Reason_ID),
    CONSTRAINT CHK_RET_STATUS CHECK (Return_Status IN ('Requested', 'Pending', 'Approved', 'Rejected', 'Completed', 'Cancelled')),
    CONSTRAINT CHK_REF_STATUS CHECK (Refund_Status IN ('Pending', 'Processing', 'Completed', 'Rejected', 'Not Applicable')),
    CONSTRAINT CHK_RET_QTY CHECK (Quantity >= 1),
    CONSTRAINT CHK_RET_AMT CHECK (Refund_Amount >= 0),
    CONSTRAINT CHK_RET_DAYS CHECK (Days_To_Return >= 0),
    CONSTRAINT CHK_REF_DAYS CHECK (Days_To_Refund IS NULL OR Days_To_Refund >= 0),
    CONSTRAINT CHK_EXP_FLAG CHECK (Is_Expedited_Refund IN ('Yes', 'No'))
);

-- Indexes for analytical query performance
CREATE INDEX IDX_FACT_RET_DATE     ON FACT_PRODUCT_RETURN (Return_Date);
CREATE INDEX IDX_FACT_RET_CAT      ON FACT_PRODUCT_RETURN (Product_Category);
CREATE INDEX IDX_FACT_RET_STATUS   ON FACT_PRODUCT_RETURN (Return_Status, Refund_Status);
CREATE INDEX IDX_FACT_RET_SUPPLIER ON FACT_PRODUCT_RETURN (Supplier);
CREATE INDEX IDX_ORD_PURCH_DATE    ON DIM_ORDER (Purchase_Date);
