-- 数据中心运行监控 - MySQL 数据库结构

CREATE DATABASE IF NOT EXISTS datacenter
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE datacenter;

DROP TABLE IF EXISTS disk_tsar;
DROP TABLE IF EXISTS pref_tsar;
DROP TABLE IF EXISTS mod_detail;
DROP TABLE IF EXISTS host_detail;

CREATE TABLE host_detail (
  hostid    VARCHAR(32)  NOT NULL PRIMARY KEY COMMENT '主机ID',
  hostname  VARCHAR(128) NOT NULL COMMENT '主机名',
  owner     VARCHAR(64)  NOT NULL COMMENT '负责人',
  model     VARCHAR(64)  NOT NULL COMMENT '机型',
  location1 VARCHAR(32)  NOT NULL COMMENT '机房',
  location2 VARCHAR(32)  NOT NULL COMMENT '机柜'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='主机明细表';

CREATE TABLE mod_detail (
  `mod`   VARCHAR(64)  NOT NULL PRIMARY KEY COMMENT '指标代码',
  `type`  VARCHAR(16)  NOT NULL COMMENT '指标大类 disk/pref',
  `desc`  VARCHAR(128) NOT NULL COMMENT '指标描述',
  unit    VARCHAR(32)  NOT NULL COMMENT '单位',
  tag     VARCHAR(64)  NOT NULL COMMENT '指标标签'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='指标字典表';

CREATE TABLE disk_tsar (
  id     BIGINT AUTO_INCREMENT PRIMARY KEY,
  ts     BIGINT        NOT NULL COMMENT '毫秒时间戳',
  hostid VARCHAR(32)   NOT NULL COMMENT '主机ID',
  `type` VARCHAR(16)   NOT NULL DEFAULT 'disk',
  `mod`  VARCHAR(64)   NOT NULL COMMENT '指标代码',
  `value` DECIMAL(16,2) NOT NULL COMMENT '采样值',
  tag    VARCHAR(64)   NOT NULL COMMENT '指标标签',
  INDEX idx_disk_host_ts (hostid, ts),
  INDEX idx_disk_mod (`mod`),
  INDEX idx_disk_ts (ts),
  CONSTRAINT fk_disk_host FOREIGN KEY (hostid) REFERENCES host_detail(hostid),
  CONSTRAINT fk_disk_mod FOREIGN KEY (`mod`) REFERENCES mod_detail(`mod`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='磁盘监控时序表';

CREATE TABLE pref_tsar (
  id     BIGINT AUTO_INCREMENT PRIMARY KEY,
  ts     BIGINT        NOT NULL COMMENT '毫秒时间戳',
  hostid VARCHAR(32)   NOT NULL COMMENT '主机ID',
  `type` VARCHAR(16)   NOT NULL DEFAULT 'pref',
  `mod`  VARCHAR(64)   NOT NULL COMMENT '指标代码',
  `value` DECIMAL(16,2) NOT NULL COMMENT '采样值',
  tag    VARCHAR(64)   NOT NULL COMMENT '指标标签',
  INDEX idx_pref_host_ts (hostid, ts),
  INDEX idx_pref_mod (`mod`),
  INDEX idx_pref_ts (ts),
  CONSTRAINT fk_pref_host FOREIGN KEY (hostid) REFERENCES host_detail(hostid),
  CONSTRAINT fk_pref_mod FOREIGN KEY (`mod`) REFERENCES mod_detail(`mod`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='性能监控时序表';
