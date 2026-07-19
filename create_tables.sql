USE [NetflixDB]
GO

/****** Object:  Table [dbo].[netflix_titles]    Script Date: 7/19/2026 5:15:38 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[netflix_titles](
	[show_id] [varchar](50) NOT NULL,
	[type] [varchar](50) NULL,
	[title] [nvarchar](500) NULL,
	[director] [nvarchar](500) NULL,
	[cast] [nvarchar](max) NULL,
	[country] [nvarchar](500) NULL,
	[date_added] [date] NULL,
	[release_year] [int] NULL,
	[rating] [varchar](50) NULL,
	[duration] [varchar](50) NULL,
	[listed_in] [nvarchar](500) NULL,
	[description] [nvarchar](max) NULL,
PRIMARY KEY CLUSTERED 
(
	[show_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]
GO


