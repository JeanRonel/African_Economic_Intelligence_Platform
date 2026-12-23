drop schema if  exists public cascade; -- suppression de toutes les tables 
CREATE SCHEMA public ; -- Creation des tables

create table pays (
	id_pays serial not null primary key,
	code_pays varchar(10) not null,
	nom_pays varchar(50) not null
);
create table indicateurs(
	id_indicateur serial not null primary key,
	nom_indicateur varchar(50) not null,
	code varchar(50) not null,
	description varchar(50)
);
create table annee (
	id_annee serial primary key,
	annee int not null
);
create table mesure (
	id_annee int references annee(id_annee) on delete cascade on update cascade,
	id_pays int references pays(id_pays) on delete cascade on update cascade,
	id_indicateur int references indicateurs(id_indicateur) on delete cascade on update cascade,
	valeur decimal(20,4), 
	primary key (id_annee, id_pays, id_indicateur)
);

insert into pays(code_pays,nom_pays) values ('BEN', 'Bénin'),
('SEN', 'Sénégal'),
('CIV', 'Côte d''Ivoire'),
('NGA', 'Nigeria'),
('GHA', 'Ghana');

insert into annee(annee) select generate_series(2000,2025); 

 insert into indicateurs (nom_indicateur, code, description) values
('pib', 'NY.GDP.MKTP.CD', 'PIB en dollars courants'),
('inflation', 'FP.CPI.TOTL.ZG', 'Inflation, prix à la consommation (% annuel)'),
('chomage', 'SL.UEM.TOTL.ZS', 'Chômage, total (% de la population active)'),
('population', 'SP.POP.TOTL', 'Population totale'),
('pib_par_habitant', 'NY.GDP.PCAP.CD', 'PIB par habitant en dollars courants'),
('dette_exterieure', 'DT.DOD.DECT.GN.ZS', 'Dette extérieure (% du revenu national brut)');

select * from indicateurs